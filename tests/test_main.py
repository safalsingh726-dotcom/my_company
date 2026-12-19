from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "TechNova Backend Running"
    }


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy"
    }
    
def test_api_info_endpoint():
    response = client.get("/api/v1/info")

    assert response.status_code == 200
    assert response.json() == {
        "application": "TechNova Employee Management API",
        "version": "1.0.0",
        "environment": "development"
    }