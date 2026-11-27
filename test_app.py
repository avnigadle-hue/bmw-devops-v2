
from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"BMW DevOps Monitoring System V2" in response.data


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_metrics():
    client = app.test_client()
    response = client.get("/metrics")

    assert response.status_code == 200

    data = response.get_json()

    assert "cpu" in data
    assert "memory" in data
    assert "disk" in data

    assert 0 <= data["cpu"] <= 100
    assert 0 <= data["memory"] <= 100
    assert 0 <= data["disk"] <= 100
