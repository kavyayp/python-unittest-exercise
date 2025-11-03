# tests/test_orders.py

def test_create_and_get_order(client):
    # create customer
    cust = client.post("/customers", json={"customer_id": "C500", "name": "Test Cust"}).get_json()
    # create product
    prod = client.post("/products", json={"product_id": "P500", "name": "Pen", "unit_price": 10.0}).get_json()

    # create order
    payload = {"order_id": "O500", "customer_id": cust["id"], "product_id": prod["id"], "quantity": 3}
    resp = client.post("/orders", json=payload)
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["total_price"] == 30.0  # 10 * 3

    # get order
    resp2 = client.get(f"/orders/{payload['order_id']}")
    assert resp2.status_code == 200
    got = resp2.get_json()
    assert got["order_id"] == "O500"


def test_get_orders_by_customer(client):
    cust = client.post("/customers", json={"customer_id": "C501", "name": "CustX"}).get_json()
    prod = client.post("/products", json={"product_id": "P501", "name": "Book", "unit_price": 100.0}).get_json()

    # create 2 orders
    client.post("/orders", json={"order_id": "O501", "customer_id": cust["id"], "product_id": prod["id"], "quantity": 1})
    client.post("/orders", json={"order_id": "O502", "customer_id": cust["id"], "product_id": prod["id"], "quantity": 2})

    resp = client.get(f"/orders/customer/{cust['id']}")
    assert resp.status_code == 200
    orders = resp.get_json()
    assert len(orders) == 2


def test_duplicate_order_returns_conflict(client):
    cust = client.post("/customers", json={"customer_id": "C502", "name": "DupCust"}).get_json()
    prod = client.post("/products", json={"product_id": "P502", "name": "DupProd", "unit_price": 50.0}).get_json()

    payload = {"order_id": "O503", "customer_id": cust["id"], "product_id": prod["id"], "quantity": 1}
    r1 = client.post("/orders", json=payload)
    assert r1.status_code == 201

    r2 = client.post("/orders", json=payload)
    assert r2.status_code == 409
    assert r2.get_json() == {"error": "order_id already exists"}
