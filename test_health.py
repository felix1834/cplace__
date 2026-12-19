from fastapi.testclient import TestClient
from app.main import app

def test_health():
    with TestClient(app) as client:
        response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_dashboard_and_domain_catalogue():
    with TestClient(app) as client:
        assert client.get("/").status_code == 200
        assert client.get("/api/v1/domains").status_code == 401
        response = client.get("/api/v1/domains", headers={"X-API-Key": "local-development-key-change-me"})
        assert response.status_code == 200
        assert "catalogue" in response.json()["domains"]
