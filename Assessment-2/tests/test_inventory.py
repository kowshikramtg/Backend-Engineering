def create_product(client):
    response = client.post("/products", json={
        "name": "Keyboard",
        "sku": "KEY001",
        "price": 1500,
        "stock": 10
    })
    return response.json()["id"]


def test_add_stock(client):
    product_id = create_product(client)

    response = client.post(
        f"/products/{product_id}/stock",
        json={"quantity": 5, "operation": "add"}
    )

    assert response.status_code == 200
    assert response.json()["stock"] == 15


def test_reduce_stock(client):
    product_id = create_product(client)

    response = client.post(
        f"/products/{product_id}/stock",
        json={"quantity": 4, "operation": "reduce"}
    )

    assert response.status_code == 200
    assert response.json()["stock"] == 6


def test_insufficient_stock(client):
    product_id = create_product(client)

    response = client.post(
        f"/products/{product_id}/stock",
        json={"quantity": 20, "operation": "reduce"}
    )

    assert response.status_code == 409


def test_get_stock(client):
    product_id = create_product(client)

    response = client.get(f"/products/{product_id}/stock")

    assert response.status_code == 200
    assert response.json()["available_stock"] == 10