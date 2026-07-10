import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


def test_application_health_integration(client):
    response = client.get("/health")

    assert response.status_code == 200

    data = response.get_json()

    assert data is not None
    assert data.get("status") == "healthy"


def test_application_readiness_integration(client):
    response = client.get("/ready")

    assert response.status_code == 200

    data = response.get_json()

    assert data is not None
    assert data.get("status") == "ready"


def test_root_api_integration(client):
    response = client.get("/")

    assert response.status_code == 200

    data = response.get_json()

    assert data is not None
    assert "bank" in data
    assert "service" in data
    assert "status" in data
    assert "version" in data


def test_metrics_endpoint_integration(client):
    response = client.get("/metrics")

    assert response.status_code == 200


def test_invalid_endpoint_integration(client):
    response = client.get("/invalid-endpoint")

    assert response.status_code == 404