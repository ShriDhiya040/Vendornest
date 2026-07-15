from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_get_vendors():
    response = client.get("/vendors")
    assert response.status_code == 200


def test_get_contracts():
    response = client.get("/contracts")
    assert response.status_code == 200


def test_semantic_search():
    response = client.get("/search/?query=payment")
    assert response.status_code == 200


def test_risk_assessment():
    response = client.get("/risk/5")
    assert response.status_code in [200, 404]