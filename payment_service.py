from uuid import uuid4
from sqlalchemy import select
from app.core.config import settings
from app.db.models import PaymentAttempt
from app.integrations.nexa import NexaAdapter

async def initiate_payment(db, order):
    existing = db.scalar(select(PaymentAttempt).where(PaymentAttempt.order_reference == order.order_reference, PaymentAttempt.status.in_(["MOCK_PENDING", "PENDING"])))
    if existing:
        return {"payment_reference": existing.payment_reference, "order_reference": order.order_reference,
                "amount": str(existing.amount), "currency": existing.currency, "status": existing.status, "mode": existing.mode}
    if settings.payment_mode == "mock":
        attempt = PaymentAttempt(payment_reference=f"MOCK-{uuid4().hex[:16].upper()}", order_reference=order.order_reference,
                                 amount=order.total_amount, currency=order.currency, mode="mock", status="MOCK_PENDING")
        db.add(attempt); db.commit(); db.refresh(attempt)
        return {"payment_reference": attempt.payment_reference, "order_reference": order.order_reference,
                "amount": str(order.total_amount), "currency": order.currency, "status": attempt.status, "mode": "mock"}
    return await NexaAdapter().create_payment_intent(order_reference=order.order_reference,
        amount=str(order.total_amount), currency=order.currency, metadata={"channel": order.channel})
