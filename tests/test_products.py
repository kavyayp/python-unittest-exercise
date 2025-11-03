# tests/test_products.py

def test_create_and_get_product(client):
    payload = {"product_id": "P001", "name": "Mouse", "unit_price": 499.0, "units_in_stock": 20}
    resp = client.post("/products", json=payload)
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["product_id"] == "P001"
    assert data["name"] == "Mouse"

    resp2 = client.get(f"/products/{payload['product_id']}")
    assert resp2.status_code == 200
    got = resp2.get_json()
    assert got["unit_price"] == 499.0


def test_update_product(client):
    payload = {"product_id": "P002", "name": "Keyboard", "unit_price": 899.0}
    client.post("/products", json=payload)

    update = {"name": "Mechanical Keyboard", "unit_price": 1299.0, "units_in_stock": 50}
    resp = client.put(f"/products/{payload['product_id']}", json=update)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["name"] == "Mechanical Keyboard"
    assert data["units_in_stock"] == 50


def test_duplicate_product_returns_conflict(client):
    payload = {"product_id": "DUPP", "name": "Duplicate", "unit_price": 100.0}
    r1 = client.post("/products", json=payload)
    assert r1.status_code == 201
    r2 = client.post("/products", json=payload)
    assert r2.status_code == 409
    assert r2.get_json() == {"error": "product_id already exists"}


def test_get_nonexistent_product_returns_404(client):
    resp = client.get("/products/NOTEXIST")
    assert resp.status_code == 404
    assert resp.get_json() == {"error": "Not found"}
