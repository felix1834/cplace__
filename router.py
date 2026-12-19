import json
from fastapi import APIRouter, Depends, HTTPException, Request, Header
from sqlalchemy import select, func
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models import (Product, Order, Supplier, FinancialObligation, IntegrationEvent,
                           InventoryBalance, Customer, Partner, Shipment, PaymentAttempt, AuditLog)
from app.schemas import (ProductCreate, ProductRead, OrderCreate, OrderRead, ObligationCreate,
                         SupplierCreate, CustomerCreate, PartnerCreate, StockSet, ObligationDecision, ShipmentCreate)
from app.services.order_service import create_order
from app.services.payment_service import initiate_payment
from app.core.security import require_dev_key, verify_webhook_signature
from app.core.config import settings
from app.domains import CAPABILITIES

router = APIRouter(dependencies=[Depends(require_dev_key)])

@router.get("/system/overview", tags=["Administration"])
def overview(db: Session = Depends(get_db)):
    return {"products": db.scalar(select(func.count(Product.id))) or 0,
            "orders": db.scalar(select(func.count(Order.id))) or 0,
            "customers": db.scalar(select(func.count(Customer.id))) or 0,
            "suppliers": db.scalar(select(func.count(Supplier.id))) or 0,
            "partners": db.scalar(select(func.count(Partner.id))) or 0,
            "open_obligations": db.scalar(select(func.count(FinancialObligation.id)).where(FinancialObligation.status == "PENDING_ELIGIBILITY")) or 0,
            "payment_mode": settings.payment_mode}

@router.get("/catalogue/products", response_model=list[ProductRead], tags=["Catalogue"])
def list_products(db: Session = Depends(get_db)):
    return list(db.scalars(select(Product).where(Product.is_active.is_(True)).order_by(Product.id)))

@router.post("/catalogue/products", response_model=ProductRead, tags=["Catalogue"])
def add_product(payload: ProductCreate, db: Session = Depends(get_db)):
    if db.scalar(select(Product).where(Product.sku == payload.sku)): raise HTTPException(409, "SKU already exists")
    obj = Product(**payload.model_dump()); db.add(obj); db.commit(); db.refresh(obj); return obj

@router.put("/inventory/products/{product_id}/stock", tags=["Inventory"])
def set_stock(product_id: int, payload: StockSet, db: Session = Depends(get_db)):
    if not db.get(Product, product_id): raise HTTPException(404, "Product not found")
    stock = db.scalar(select(InventoryBalance).where(InventoryBalance.product_id == product_id, InventoryBalance.location_code == payload.location_code))
    if stock is None:
        stock = InventoryBalance(product_id=product_id, location_code=payload.location_code, quantity_on_hand=payload.quantity)
        db.add(stock)
    else:
        if payload.quantity < stock.quantity_reserved: raise HTTPException(409, "Stock cannot be set below reserved quantity")
        stock.quantity_on_hand = payload.quantity
    db.add(AuditLog(action="STOCK_ADJUSTED", entity_type="PRODUCT", entity_reference=str(product_id), details=payload.model_dump()))
    db.commit(); return {"product_id": product_id, "location_code": payload.location_code, "quantity_on_hand": stock.quantity_on_hand, "quantity_reserved": stock.quantity_reserved}

@router.get("/inventory", tags=["Inventory"])
def inventory(db: Session = Depends(get_db)):
    rows = db.execute(select(InventoryBalance, Product).join(Product, Product.id == InventoryBalance.product_id)).all()
    return [{"product_id": p.id, "sku": p.sku, "product": p.name, "location": s.location_code,
             "on_hand": s.quantity_on_hand, "reserved": s.quantity_reserved,
             "available": s.quantity_on_hand - s.quantity_reserved} for s, p in rows]

@router.post("/orders", response_model=OrderRead, tags=["Orders"])
def add_order(payload: OrderCreate, db: Session = Depends(get_db)): return create_order(db, payload)

@router.get("/orders", tags=["Orders"])
def list_orders(db: Session = Depends(get_db)):
    return list(db.scalars(select(Order).order_by(Order.created_at.desc()).limit(200)))

@router.get("/orders/{order_reference}", response_model=OrderRead, tags=["Orders"])
def read_order(order_reference: str, db: Session = Depends(get_db)):
    obj = db.scalar(select(Order).where(Order.order_reference == order_reference))
    if not obj: raise HTTPException(404, "Order not found")
    return obj

@router.post("/orders/{order_reference}/payment-intent", tags=["Payments"])
async def payment_intent(order_reference: str, db: Session = Depends(get_db)):
    obj = db.scalar(select(Order).where(Order.order_reference == order_reference))
    if not obj: raise HTTPException(404, "Order not found")
    return await initiate_payment(db, obj)

@router.post("/customers", tags=["Customers"])
def add_customer(payload: CustomerCreate, db: Session = Depends(get_db)):
    if db.scalar(select(Customer).where(Customer.customer_reference == payload.customer_reference)): raise HTTPException(409, "Customer reference exists")
    obj = Customer(**payload.model_dump()); db.add(obj); db.commit(); db.refresh(obj)
    return {"id": obj.id, "customer_reference": obj.customer_reference, "status": obj.status}

@router.get("/customers", tags=["Customers"])
def customers(db: Session = Depends(get_db)): return list(db.scalars(select(Customer).order_by(Customer.id.desc()).limit(200)))

@router.post("/suppliers", tags=["Suppliers"])
def add_supplier(payload: SupplierCreate, db: Session = Depends(get_db)):
    if db.scalar(select(Supplier).where(Supplier.supplier_code == payload.supplier_code)): raise HTTPException(409, "Supplier code exists")
    obj = Supplier(**payload.model_dump()); db.add(obj); db.commit(); db.refresh(obj)
    return {"id": obj.id, "supplier_code": obj.supplier_code, "status": obj.status}

@router.get("/suppliers", tags=["Suppliers"])
def suppliers(db: Session = Depends(get_db)): return list(db.scalars(select(Supplier).order_by(Supplier.id.desc()).limit(200)))

@router.post("/partners", tags=["Dropshippers and affiliates"])
def add_partner(payload: PartnerCreate, db: Session = Depends(get_db)):
    if db.scalar(select(Partner).where(Partner.partner_reference == payload.partner_reference)) or db.scalar(select(Partner).where(Partner.referral_code == payload.referral_code)):
        raise HTTPException(409, "Partner reference or referral code exists")
    obj = Partner(**payload.model_dump()); db.add(obj); db.commit(); db.refresh(obj)
    return {"id": obj.id, "partner_reference": obj.partner_reference, "referral_code": obj.referral_code, "status": obj.status}

@router.get("/partners", tags=["Dropshippers and affiliates"])
def partners(db: Session = Depends(get_db)): return list(db.scalars(select(Partner).order_by(Partner.id.desc()).limit(200)))

@router.post("/finance/obligations", tags=["Finance"])
def add_obligation(payload: ObligationCreate, db: Session = Depends(get_db)):
    if db.scalar(select(FinancialObligation).where(FinancialObligation.obligation_reference == payload.obligation_reference)): raise HTTPException(409, "Obligation reference exists")
    obj = FinancialObligation(**payload.model_dump()); db.add(obj); db.commit(); db.refresh(obj)
    return {"id": obj.id, "reference": obj.obligation_reference, "status": obj.status}

@router.get("/finance/obligations", tags=["Finance"])
def obligations(db: Session = Depends(get_db)): return list(db.scalars(select(FinancialObligation).order_by(FinancialObligation.id.desc()).limit(200)))

@router.post("/finance/obligations/{reference}/review", tags=["Finance"])
def review_obligation(reference: str, payload: ObligationDecision, db: Session = Depends(get_db)):
    obj = db.scalar(select(FinancialObligation).where(FinancialObligation.obligation_reference == reference))
    if not obj: raise HTTPException(404, "Obligation not found")
    if obj.status != "PENDING_ELIGIBILITY": raise HTTPException(409, "Only pending obligations can be reviewed")
    obj.status = "ELIGIBLE_FOR_NEXA_REVIEW" if payload.eligible else "ON_HOLD"
    db.add(AuditLog(action="OBLIGATION_REVIEWED", entity_type="FINANCIAL_OBLIGATION", entity_reference=reference,
                    details={"eligible": payload.eligible, "review_note": payload.review_note}))
    db.commit(); return {"reference": reference, "status": obj.status, "note": "No payout was initiated. NEXA execution requires a separately verified integration."}

@router.post("/fulfilment/shipments", tags=["Fulfilment and logistics"])
def create_shipment(payload: ShipmentCreate, db: Session = Depends(get_db)):
    if not db.scalar(select(Order).where(Order.order_reference == payload.order_reference)): raise HTTPException(404, "Order not found")
    if db.scalar(select(Shipment).where(Shipment.shipment_reference == payload.shipment_reference)): raise HTTPException(409, "Shipment reference exists")
    obj = Shipment(**payload.model_dump()); db.add(obj); db.commit(); db.refresh(obj)
    return {"id": obj.id, "shipment_reference": obj.shipment_reference, "status": obj.status}

@router.get("/fulfilment/shipments", tags=["Fulfilment and logistics"])
def shipments(db: Session = Depends(get_db)): return list(db.scalars(select(Shipment).order_by(Shipment.id.desc()).limit(200)))

@router.post("/integrations/events", tags=["Integrations"])
async def receive_event(request: Request, x_cplace_signature: str | None = Header(default=None), db: Session = Depends(get_db)):
    raw = await request.body()
    if not verify_webhook_signature(raw, x_cplace_signature): raise HTTPException(401, "Webhook signature missing or invalid")
    try: payload = json.loads(raw)
    except json.JSONDecodeError: raise HTTPException(400, "Invalid JSON")
    event_id = str(payload.get("event_id", "")).strip()
    if not event_id: raise HTTPException(422, "event_id is required")
    if db.scalar(select(IntegrationEvent).where(IntegrationEvent.event_id == event_id)):
        return {"event_id": event_id, "status": "DUPLICATE_IGNORED"}
    obj = IntegrationEvent(event_id=event_id, source=str(payload.get("source", "unknown")),
        event_type=str(payload.get("event_type", "unknown")), payload=payload, status="VERIFIED_RECEIVED")
    db.add(obj); db.commit(); return {"event_id": event_id, "status": "VERIFIED_RECEIVED"}

@router.get("/domains", tags=["Platform domains"])
def domains(): return {"domains": list(CAPABILITIES.keys()), "capabilities": CAPABILITIES}
@router.get("/domains/{domain}/capabilities", tags=["Platform domains"])
def domain_capabilities(domain: str):
    if domain not in CAPABILITIES: raise HTTPException(404, "Unknown domain")
    return {"domain": domain, "capabilities": CAPABILITIES[domain], "status": "MIXED_IMPLEMENTATION"}
