import hashlib
import hmac
from fastapi import Header, HTTPException
from app.core.config import settings

def require_dev_key(x_api_key: str | None = Header(default=None)):
    if not settings.dev_api_key or not hmac.compare_digest(x_api_key or "", settings.dev_api_key):
        raise HTTPException(status_code=401, detail="Missing or invalid API key")

def verify_webhook_signature(raw_body: bytes, signature: str | None) -> bool:
    if not settings.webhook_secret or not signature:
        return False
    expected = hmac.new(settings.webhook_secret.encode(), raw_body, hashlib.sha256).hexdigest()
    supplied = signature.removeprefix("sha256=")
    return hmac.compare_digest(expected, supplied)
