from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert "welcome to incident desk" in response.text


def test_get_tickets():
    response = client.get("/tickets")
    assert response.status_code == 200
