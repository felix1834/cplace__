# Baseline engineering audit — supplied archive and expanded package

## Baseline inspected
The supplied ZIP contained a FastAPI/SQLAlchemy starter, product/order/supplier/obligation/event models, simple product and order endpoints, a mock payment service, an intentionally blocked NEXA adapter, domain catalogue documentation and two tests.

## Confirmed baseline defects and gaps
- `pytest.ini` stored literal `\\n` text instead of actual newlines, so pytest failed during configuration parsing.
- The README described Windows 11 although the target development machine is Windows 10.
- The dashboard was a minimal title and link, not an operations landing page.
- Product and order APIs existed, but inventory records were not integrated into order creation.
- Order creation did not reserve or check stock.
- Payment intent creation returned an ephemeral mock reference without a persisted attempt record or repeat-request handling.
- Customer, partner, shipment and payment-attempt models/workflows were absent.
- Integration event intake accepted unsigned payloads and explicitly had no signature verification.
- API access used a single development key; this is not suitable for production identity, roles or tenants.
- No migration framework was configured; startup schema creation is only a prototype convenience.

## Changes made in this package
- Corrected pytest configuration and added automated commerce-flow tests.
- Added customer, partner, payment attempt and shipment records.
- Added product category field and stock adjustment/list endpoints.
- Added order stock validation and reservation against the MAIN inventory location.
- Added mock payment persistence and repeat-request reuse.
- Added supplier, partner, obligation, shipment and customer list/create APIs.
- Added manual financial-obligation eligibility review with explicit no-payout boundary.
- Added HMAC-SHA256 event signature verification and duplicate event suppression.
- Added selected audit-log records and operational overview endpoint.
- Replaced the minimal root page with a responsive operations landing page.
- Added Windows 10 runbook, implementation status register and phased roadmap.

## Verification performed
- Python bytecode compilation completed successfully.
- Automated test suite passed (see release verification in the delivery notes).
- HTTP smoke checks passed for `/`, `/health`, `/docs`, `/api/v1/domains`, `/api/v1/system/overview` and `/api/v1/inventory` using the development API key.

## Residual risks and non-implemented areas
This package is not production-ready. It does not yet include Alembic migrations, isolated test database configuration by default, multi-warehouse stock allocation, reservation expiry/release, order/payment state reconciliation, full customer privacy/consent, real authentication/RBAC/tenant isolation, rate limiting, fraud detection, procurement, warehouse management, automated commission eligibility, tax engine, returns/refunds, courier adapters, notification workers, durable event processing, production monitoring or verified live NEXA integration. SQLite locking semantics do not provide the concurrency guarantees required for high-volume stock allocation. Production rollout requires architecture review, migrations, security review, integration contract verification, load testing and recovery testing.
