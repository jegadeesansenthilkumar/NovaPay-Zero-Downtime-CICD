import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


def test_root_endpoint_contract(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.content_type == "application/json"

    data = response.get_json()

    required_fields = {
        "bank",
        "message",
        "service",
        "status",
        "version",
    }

    assert required_fields.issubset(data.keys())

    assert isinstance(data["bank"], str)
    assert isinstance(data["message"], str)
    assert isinstance(data["service"], str)
    assert isinstance(data["status"], str)
    assert isinstance(data["version"], str)


def test_health_endpoint_contract(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.content_type == "application/json"

    data = response.get_json()

    assert "status" in data
    assert isinstance(data["status"], str)


def test_readiness_endpoint_contract(client):
    response = client.get("/ready")

    assert response.status_code == 200
    assert response.content_type == "application/json"

    data = response.get_json()

    assert "status" in data
    assert isinstance(data["status"], str)


def test_metrics_endpoint_contract(client):
    response = client.get("/metrics")

    assert response.status_code == 200
    assert response.data is not None


def test_api_version_contract(client):
    response = client.get("/")
    data = response.get_json()

    assert "version" in data
    assert data["version"] == "1.0.1"