# Financial flows and obligation policy

1. Customer collection: buyer pays; NEXA executes collection and confirms status.
2. Procurement payable: CPLACE owes supplier under a purchase order; this may predate customer sale.
3. Dropshipper commission: conditional obligation after payment, fulfilment, fraud and return rules.
4. Refund: CPLACE determines commercial return/refund eligibility; NEXA executes verified refund.
5. Platform margin: revenue less COGS, discounts, taxes, fees, logistics, refunds and commissions.

Suggested state machine:
CALCULATED → PENDING_REVIEW → ELIGIBLE → SUBMITTED_TO_NEXA → PROCESSING → PAID.
Exception states: ON_HOLD, REJECTED, FAILED, CANCELLED, REVERSED, DISPUTED.

This is a proposed workflow, not a ledger or payout implementation.
