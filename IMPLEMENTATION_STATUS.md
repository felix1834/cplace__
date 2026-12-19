# Implementation status register

Status labels: IMPLEMENTED (basic prototype capability exists), PARTIALLY IMPLEMENTED, PLANNED, NOT VERIFIED.

| Capability | Status | Evidence / boundary |
|---|---|---|
| FastAPI application and OpenAPI | IMPLEMENTED | `app/main.py`, `/docs` |
| SQLAlchemy persistence | IMPLEMENTED | SQLite local; PostgreSQL URL configurable |
| Product create/list | IMPLEMENTED | `/catalogue/products` |
| Inventory adjustment/list | IMPLEMENTED | `/inventory` endpoints |
| Stock reservation on order | PARTIALLY IMPLEMENTED | MAIN location only; no expiry/release worker or multi-warehouse allocation |
| B2C/B2B order foundation | PARTIALLY IMPLEMENTED | Order channels and order lines; no cart, quotes, customer checkout UI |
| Mock payment attempt | IMPLEMENTED | `/payment-intent`; not a real payment |
| NEXA payment/payout | NOT VERIFIED | Adapter intentionally refuses unverified calls |
| Customer records | PARTIALLY IMPLEMENTED | Basic record only; no consent/profile lifecycle |
| Supplier records | PARTIALLY IMPLEMENTED | Basic onboarding record only |
| Dropshipper/affiliate partner records | PARTIALLY IMPLEMENTED | Partner and rate storage; no attribution or commission engine |
| Financial obligations | PARTIALLY IMPLEMENTED | Record and manual eligibility review; no ledger or payout |
| Shipment records | PARTIALLY IMPLEMENTED | No courier APIs, labels, tracking or proof of delivery |
| HMAC event intake | PARTIALLY IMPLEMENTED | Signed event receipt and duplicate suppression; no event processing pipeline |
| Audit log | PARTIALLY IMPLEMENTED | Selected actions only; no immutable external audit store |
| Authentication/RBAC/tenant isolation | PLANNED | Shared development key is not production-grade |
| Returns/refunds | PLANNED | Commercial policy and NEXA refund boundary need implementation |
| Procurement/warehousing | PLANNED | No purchase order or goods-receipt workflow yet |
| Campaigns/marketing | PLANNED | No campaign engine yet |
| Analytics | PARTIALLY IMPLEMENTED | Basic counts only |
| Production deployment | NOT VERIFIED | No cloud resources provisioned |

This register must be updated as code and tests are added. Documentation alone does not change a capability's implementation status.
