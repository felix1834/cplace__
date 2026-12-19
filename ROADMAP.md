# CPLACE.MARKET engineering roadmap

## Phase 0 — Runnable foundation (current package)
Windows-compatible FastAPI service, local SQLite, OpenAPI, basic product/customer/supplier/partner records, order and stock reservation, mock payment attempts, obligations, shipment records, signed event intake and baseline tests.

## Phase 1 — Commerce integrity
Alembic migrations; isolated test database; product variants and categories; price books; customer/business accounts; cart and checkout; quote workflow; inventory movement ledger; reservation expiry/release; cancellation and order state machine; concurrency tests; idempotency conflict semantics.

## Phase 2 — Procurement and fulfilment
Supplier due diligence; requisitions and purchase orders; goods receipt and inspection; supplier invoices; warehouse/bin/location model; picking/packing; shipment allocation; courier adapter contract; tracking events; proof of delivery; returns and disposition.

## Phase 3 — Partner economy and commercial finance
Referral attribution; versioned commission plans; commission accrual only after agreed eligibility gates; statements; fraud/return hold windows; tax and fee calculation; reconciliation references; refund recommendations. CPLACE records commercial obligations; NEXA remains the payment/ledger/payout authority.

## Phase 4 — NEXA integration
Obtain and audit actual NEXA OpenAPI documentation. Verify authentication, merchant/account scope, payment intent, callback signature, event IDs, idempotency, status enquiry, refunds, payout submission, reconciliation and failure semantics. Implement a sandbox adapter and contract tests before live access. Never infer endpoint names or schemas.

## Phase 5 — Production security and reliability
User identity, MFA, RBAC, tenant isolation, secrets management, rate limiting, CSRF protections for browser sessions, privacy controls, encryption, audit retention, backups, restore drills, monitoring, alerting, durable background workers, outbox/inbox processing and incident response.

## Phase 6 — Multi-country operations and scale
Country-specific tax/currency/shipping rules, language/localization, supplier network, regional fulfilment, multi-currency accounting interfaces, service-level monitoring, load testing, capacity planning and staged country rollout.
