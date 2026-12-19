# CPLACE.MARKET — Expanded runnable prototype

CPLACE.MARKET is an API-first foundation for an African B2C + B2B commerce and marketplace platform. This package extends the supplied skeleton rather than replacing its architecture.

## Current implementation status

| Domain | Status in this package |
|---|---|
| Product catalogue | Basic product create/list |
| Inventory | Stock balances, adjustments and order reservations |
| Commerce | B2C/B2B/dropship/affiliate order creation and lookup |
| Payments | Mock payment attempts only; NEXA adapter remains disabled |
| Customers | Basic customer records |
| Suppliers | Basic supplier records |
| Dropshippers/affiliates | Partner records and commission-rate storage; no automatic commission calculation |
| Finance | Commercial obligations and manual eligibility review; no ledger or payout |
| Fulfilment/logistics | Shipment records; no courier dispatch or live tracking |
| Integrations | HMAC-verified event intake; no event-driven business automation yet |
| Security | Shared development API key and webhook HMAC; no production identity/RBAC/tenant isolation |
| Analytics | Basic operational counts only |
| Returns, procurement, warehouse, campaigns, tax, fraud | Documented/planned; not implemented as complete workflows |

## Windows 10 setup

Prerequisite: install Python 3.11 or 3.12 (64-bit) and ensure the Python launcher `py` is available. Open PowerShell in this extracted project directory.

1. Create the environment: `py -3.12 -m venv .venv`
2. Install dependencies: `& .\.venv\Scripts\python.exe -m pip install --upgrade pip`
3. Install project packages: `& .\.venv\Scripts\python.exe -m pip install -r requirements.txt`
4. Create local configuration: `Copy-Item .env.example .env`
5. Start the API: `& .\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload`
6. Open `http://127.0.0.1:8000` for the dashboard, `http://127.0.0.1:8000/docs` for API operations, and `http://127.0.0.1:8000/health` for health status.

You can alternatively run `scripts\\run_dev.ps1`. If PowerShell blocks scripts, use the direct commands above; do not change the machine execution policy just for this project.

## API authentication

All `/api/v1/*` routes require the `X-API-Key` header. The local default is `local-development-key-change-me`. Change `DEV_API_KEY` in `.env` before sharing the service or exposing any network interface. The dashboard itself is informational; API actions are performed through `/docs` or an API client.

## Database

SQLite is the default for local simulation. The database file is `cplace_market_dev.db`. For shared testing or cloud deployment, configure a dedicated PostgreSQL database with `DATABASE_URL`. Never point CPLACE.MARKET at the NEXA database. CPLACE.MARKET must communicate with NEXA through verified APIs/events only.

The current startup uses SQLAlchemy `create_all` for prototype convenience. It is not a production migration strategy. Add Alembic migrations before preserving production data or deploying schema changes.

## Payment and financial safety

`PAYMENT_MODE=mock` is the only usable mode in this package. Mock attempts are records for workflow testing, not proof of payment. NEXA integration is intentionally blocked until the real NEXA OpenAPI contract, authentication, idempotency, callback signatures, refund and payout schemas are verified. Do not set live payment credentials in this prototype.

Customer collection, supplier procurement payable, dropshipper commission, refund and platform margin are distinct commercial concepts. A supplier payable must not be generated from every retail order automatically. Partner commission must be subject to the approved contract and payment, fulfilment, return and fraud checks. An eligible obligation does not mean money has been paid.

## Tests

Run `scripts\\test.ps1`, or execute `& .\\.venv\\Scripts\\python.exe -m pytest -q`. Tests use the configured database; for clean test isolation configure a dedicated test database before running them. Do not run automated tests against a production database.

## Cloud deployment boundary

A cloud deployment requires a managed PostgreSQL database, environment secrets, HTTPS, restricted network access, backups, monitoring and a production authentication design. SQLite on an ephemeral application filesystem is not suitable for persistent hosted operation. No cloud service has been provisioned by this package.

## Important limitations

This is a runnable development prototype, not a complete production marketplace. It does not yet implement a full storefront, cart/checkout UI, procurement lifecycle, warehouse operations, courier integrations, returns/refunds, automatic commissions, tax engine, multi-tenant RBAC, fraud detection, notification workers, reconciliation, or live NEXA payment/payout operations. These are explicit next engineering phases, not implied completed features.
