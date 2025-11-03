# tests/test_customers.py
import json

def test_create_and_get_customer(client):
    payload = {"customer_id": "C001", "name": "Kavya", "contact_email": "k@example.com"}
    resp = client.post("/customers", json=payload)
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["customer_id"] == "C001"
    assert data["name"] == "Kavya"

    # get
    resp2 = client.get(f"/customers/{payload['customer_id']}")
    assert resp2.status_code == 200
    got = resp2.get_json()
    assert got["contact_email"] == "k@example.com"


def test_update_customer(client):
    payload = {"customer_id": "C002", "name": "Ash"}
    client.post("/customers", json=payload)

    update = {"name": "Ashwin", "contact_email": "ash@example.com"}
    resp = client.put(f"/customers/{payload['customer_id']}", json=update)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["name"] == "Ashwin"
    assert data["contact_email"] == "ash@example.com"


def test_duplicate_customer_returns_conflict(client):
    # first create should succeed
    payload = {"customer_id": "DUP1", "name": "Dup User"}
    r1 = client.post("/customers", json=payload)
    assert r1.status_code == 201

    # second create with same customer_id should return 409 Conflict
    r2 = client.post("/customers", json=payload)
    assert r2.status_code == 409
    assert r2.get_json() == {"error": "customer_id already exists"}


def test_get_nonexistent_customer_returns_404(client):
    resp = client.get("/customers/NO_SUCH_ID")
    assert resp.status_code == 404
    assert resp.get_json() == {"error": "Not found"}
