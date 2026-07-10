from app import app


def test_home_page():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"NovaPay Digital Bank" in response.data


def test_health_check():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert b"healthy" in response.data


def test_readiness_check():
    client = app.test_client()
    response = client.get("/ready")
    assert response.status_code == 200
    assert b"ready" in response.data


def test_transfer_money():
    client = app.test_client()
    response = client.post("/api/transfer", json={
        "from_account": "ACC1001",
        "to_account": "ACC2002",
        "amount": 500
    })
    assert response.status_code == 201
    assert b"success" in response.data
