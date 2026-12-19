import asyncio
import pytest
from app.integrations.nexa import NexaAdapter, NexaNotConfigured

def test_nexa_adapter_is_not_a_guessed_live_integration():
    async def run():
        with pytest.raises(NexaNotConfigured):
            await NexaAdapter().create_payment_intent(order_reference="TEST-001", amount="10.00", currency="KES", metadata={})
    asyncio.run(run())
