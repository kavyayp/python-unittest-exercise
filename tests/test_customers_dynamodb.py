import pytest
from moto import mock_aws as mock_dynamodb
from app import create_app
import pytest


@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client
        
@mock_dynamodb
def test_create_and_get_customer(client):
    payload = {
        "customer_id": "C100",
        "name": "Nandeesh",
        "contact_email": "nandeesh@example.com"
    }
    resp = client.post("/customers", json=payload)
    assert resp.status_code == 201

    # Fetch same customer
    resp2 = client.get("/customers/C100")
    assert resp2.status_code == 200
    data = resp2.get_json()
    assert data["name"] == "Nandeesh"

@mock_dynamodb
def test_update_customer(client):
    payload = {
        "customer_id": "C101",
        "name": "Kavya",
        "contact_email": "kavya@example.com"
    }
    client.post("/customers", json=payload)

    update = {"name": "Kavya Rao"}
    resp = client.put("/customers/C101", json=update)
    assert resp.status_code == 200
