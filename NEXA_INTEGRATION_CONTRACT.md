# NEXA integration contract — draft, not verified

Do not assume any endpoint path or request schema in this document. First audit the actual NEXA
repository and OpenAPI document. Confirm API version, base URL, client authentication, payment
intent schema, payment inquiry, webhook signature algorithm, idempotency, refunds, payout
beneficiary schema, payout status inquiry, limits, errors, timeout and currency precision.

Conceptual operations:
- CPLACE → NEXA: create payment intent.
- CPLACE → NEXA: query payment status after uncertain timeout.
- NEXA → CPLACE: signed payment status event.
- CPLACE → NEXA: submit an approved commercial obligation.
- NEXA → CPLACE: signed payout status event.
- Both: reconciliation.

Security: TLS, dedicated client credentials, least privilege, tenant scope, idempotency keys,
event signatures, timestamp/nonce validation, replay protection and audit correlation IDs.
CPLACE may submit a commercial obligation; NEXA must independently validate and own financial
ledger and execution state. No direct database sharing.
