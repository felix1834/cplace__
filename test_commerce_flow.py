from fastapi.testclient import TestClient
from app.main import app

HEADERS = {"X-API-Key": "local-development-key-change-me"}

def test_product_stock_order_and_mock_payment():
    with TestClient(app) as client:
        suffix = "T" + __import__("uuid").uuid4().hex[:8]
        p = client.post("/api/v1/catalogue/products", headers=HEADERS, json={"sku":suffix,"name":"Test item","unit_price":"125.00","currency":"KES"})
        assert p.status_code == 200, p.text
        product_id = p.json()["id"]
        stock = client.put(f"/api/v1/inventory/products/{product_id}/stock", headers=HEADERS, json={"quantity":5,"location_code":"MAIN"})
        assert stock.status_code == 200
        order_ref = "ORD-" + suffix
        order = client.post("/api/v1/orders", headers=HEADERS, json={"order_reference":order_ref,"idempotency_key":"IDEMP-"+suffix,"currency":"KES","items":[{"product_id":product_id,"quantity":2}]})
        assert order.status_code == 200, order.text
        assert str(order.json()["total_amount"]) == "250.00"
        inventory = client.get("/api/v1/inventory", headers=HEADERS).json()
        row = next(x for x in inventory if x["product_id"] == product_id)
        assert row["available"] == 3 and row["reserved"] == 2
        pay = client.post(f"/api/v1/orders/{order_ref}/payment-intent", headers=HEADERS)
        assert pay.status_code == 200, pay.text
        assert pay.json()["mode"] == "mock"
        pay2 = client.post(f"/api/v1/orders/{order_ref}/payment-intent", headers=HEADERS)
        assert pay2.json()["payment_reference"] == pay.json()["payment_reference"]

def test_order_rejects_insufficient_stock():
    with TestClient(app) as client:
        suffix = "T" + __import__("uuid").uuid4().hex[:8]
        p = client.post("/api/v1/catalogue/products", headers=HEADERS, json={"sku":suffix,"name":"No stock item","unit_price":"10.00"})
        product_id = p.json()["id"]
        client.put(f"/api/v1/inventory/products/{product_id}/stock", headers=HEADERS, json={"quantity":0})
        response = client.post("/api/v1/orders", headers=HEADERS, json={"order_reference":"ORD-"+suffix,"idempotency_key":"IDEMP-"+suffix,"items":[{"product_id":product_id,"quantity":1}]})
        assert response.status_code == 409

def test_signed_event_intake_and_duplicate_suppression(monkeypatch):
    import hashlib, hmac
    from app.core.config import settings
    secret = "test-webhook-secret"
    monkeypatch.setattr(settings, "webhook_secret", secret)
    body = __import__("json").dumps({"event_id":"evt-"+__import__("uuid").uuid4().hex,"source":"test","event_type":"order.paid"}).encode()
    signature = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    with TestClient(app) as client:
        first = client.post("/api/v1/integrations/events", headers={**HEADERS,"X-Cplace-Signature":"sha256="+signature,"Content-Type":"application/json"}, content=body)
        assert first.status_code == 200, first.text
        second = client.post("/api/v1/integrations/events", headers={**HEADERS,"X-Cplace-Signature":"sha256="+signature,"Content-Type":"application/json"}, content=body)
        assert second.status_code == 200 and second.json()["status"] == "DUPLICATE_IGNORED"
