# Testing plan

Unit: pricing, discounts, totals, commissions, return rules.
Database: constraints, rollback, migrations.
Concurrency: simultaneous stock reservation and idempotency collisions.
API: auth, authorization, validation and tenant isolation.
Contract: NEXA/courier sandbox schemas and errors.
Events: signature failures, replay, duplicates, out-of-order events and retry.
Reconciliation: paid order with missing event, duplicate payment, payout mismatch, refund.
Load: start with low virtual users on the 4 GB RAM Windows machine; monitor latency, errors,
CPU, memory and database connections before increasing.
Security/recovery: dependency and secrets scans, access controls, backup restore and worker restart.
