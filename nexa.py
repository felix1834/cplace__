from app.core.config import settings

class NexaNotConfigured(RuntimeError):
    pass

class NexaAdapter:
    """Unverified integration boundary. Do not guess existing NEXA endpoints or schemas."""
    async def create_payment_intent(self, *, order_reference: str, amount: str, currency: str, metadata: dict):
        if settings.payment_mode != "nexa" or not settings.nexa_base_url or not settings.nexa_api_key:
            raise NexaNotConfigured("NEXA integration is disabled or not configured.")
        raise NexaNotConfigured("Audit the actual NEXA OpenAPI contract before implementing this operation.")

    async def request_payout(self, **kwargs):
        raise NexaNotConfigured("Implement only after verifying the NEXA payout contract.")
