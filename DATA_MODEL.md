# Data model

Starter SQLAlchemy entities: Product, InventoryBalance, Order, OrderItem, Supplier,
FinancialObligation, IntegrationEvent and AuditLog.

Planned entities: Category, ProductVariant, ProductMedia, PriceBook, TaxRule, Promotion,
Customer, CustomerAddress, BusinessAccount, Cart, QuoteRequest, B2BContract, InventoryMovement,
StockReservation, Warehouse, StorageLocation, StockTransfer, PurchaseRequisition, PurchaseOrder,
GoodsReceipt, SupplierInvoice, Dropshipper, Attribution, CommissionPlan, CommissionEntry,
Campaign, ReferralCode, FulfilmentOrder, Shipment, TrackingEvent, DeliveryProof, ReturnRequest,
Inspection, RefundRequest, SupportCase, OutboxEvent, WebhookDelivery, ReconciliationRun,
Tenant, User, Role, Permission, ApiCredential and ConsentRecord.

Use Alembic migrations and design tenant scoping, indexes, constraints and retention before adoption.
