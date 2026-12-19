from decimal import Decimal
from pydantic import BaseModel, Field, ConfigDict

class ProductCreate(BaseModel):
    sku: str = Field(min_length=2, max_length=80)
    name: str = Field(min_length=2, max_length=200)
    description: str = ""
    unit_price: Decimal = Field(gt=0, max_digits=14, decimal_places=2)
    currency: str = Field(default="KES", min_length=3, max_length=3)
    category: str = "General"
class ProductRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int; sku: str; name: str; description: str; unit_price: Decimal; currency: str; category: str; is_active: bool
class StockSet(BaseModel):
    quantity: int = Field(ge=0)
    location_code: str = Field(default="MAIN", min_length=1, max_length=80)
class OrderLineInput(BaseModel):
    product_id: int
    quantity: int = Field(gt=0, le=10000)
class OrderCreate(BaseModel):
    order_reference: str = Field(min_length=4, max_length=80)
    idempotency_key: str = Field(min_length=8, max_length=120)
    channel: str = "B2C"
    customer_reference: str = ""
    currency: str = "KES"
    items: list[OrderLineInput] = Field(min_length=1)
class OrderRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int; order_reference: str; channel: str; customer_reference: str; status: str; currency: str; total_amount: Decimal
class SupplierCreate(BaseModel):
    supplier_code: str = Field(min_length=2, max_length=80)
    business_name: str = Field(min_length=2, max_length=200)
    contact_reference: str = ""
class CustomerCreate(BaseModel):
    customer_reference: str = Field(min_length=3, max_length=120)
    customer_type: str = "INDIVIDUAL"
    full_name: str = Field(min_length=2, max_length=200)
    email: str = ""
    phone: str = ""
class PartnerCreate(BaseModel):
    partner_reference: str
    business_name: str
    partner_type: str = "DROPSHIPPER"
    referral_code: str
    commission_rate: Decimal = Field(ge=0, le=1, max_digits=7, decimal_places=4)
class ObligationCreate(BaseModel):
    obligation_reference: str
    beneficiary_type: str
    beneficiary_reference: str
    source_order_reference: str = ""
    amount: Decimal = Field(gt=0)
    currency: str = "KES"
    reason: str
class ObligationDecision(BaseModel):
    eligible: bool
    review_note: str = Field(min_length=3, max_length=500)
class ShipmentCreate(BaseModel):
    shipment_reference: str
    order_reference: str
    carrier: str = "UNASSIGNED"
    tracking_reference: str = ""
