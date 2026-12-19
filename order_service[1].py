from decimal import Decimal
from fastapi import HTTPException
from sqlalchemy import select
from app.db.models import Product, Order, OrderItem, InventoryBalance, AuditLog

def create_order(db, payload):
    existing = db.scalar(select(Order).where(Order.idempotency_key == payload.idempotency_key))
    if existing: return existing
    if db.scalar(select(Order).where(Order.order_reference == payload.order_reference)):
        raise HTTPException(409, "Order reference already exists")
    if payload.channel not in {"B2C", "B2B", "DROPSHIP", "AFFILIATE"}:
        raise HTTPException(422, "Unsupported sales channel")
    quantities = {}
    for line in payload.items: quantities[line.product_id] = quantities.get(line.product_id, 0) + line.quantity
    total, selected = Decimal("0.00"), []
    for product_id, qty in quantities.items():
        product = db.get(Product, product_id)
        if not product or not product.is_active: raise HTTPException(404, detail=f"Active product {product_id} not found")
        if product.currency != payload.currency: raise HTTPException(422, "Order and product currencies must match")
        stock = db.scalar(select(InventoryBalance).where(InventoryBalance.product_id == product_id, InventoryBalance.location_code == "MAIN").with_for_update())
        if not stock or stock.quantity_on_hand - stock.quantity_reserved < qty:
            raise HTTPException(409, detail=f"Insufficient available stock for product {product_id}")
        total += product.unit_price * qty
        selected.append((product, qty, stock))
    order = Order(order_reference=payload.order_reference, idempotency_key=payload.idempotency_key,
                  channel=payload.channel, customer_reference=payload.customer_reference,
                  currency=payload.currency, total_amount=total)
    try:
        db.add(order); db.flush()
        for product, qty, stock in selected:
            stock.quantity_reserved += qty
            db.add(OrderItem(order_id=order.id, product_id=product.id, quantity=qty, unit_price=product.unit_price))
        db.add(AuditLog(action="ORDER_CREATED", entity_type="ORDER", entity_reference=order.order_reference,
                        details={"total": str(total), "currency": payload.currency}))
        db.commit(); db.refresh(order); return order
    except Exception:
        db.rollback(); raise
