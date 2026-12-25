def test_create_product(client):
    response = client.post("/products", json={
        "name": "Laptop",
        "description": "Gaming laptop",
        "sku": "LAP001",
        "price": 75000,
        "stock": 10
    })

    assert response.status_code == 201
    assert response.json()["name"] == "Laptop"
    assert response.json()["stock"] == 10


def test_duplicate_sku(client):
    product = {
        "name": "Mouse",
        "sku": "MOU001",
        "price": 500,
        "stock": 20
    }

    client.post("/products", json=product)
    response = client.post("/products", json=product)

    assert response.status_code == 409


def test_get_products(client):
    response = client.get("/products")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_product_not_found(client):
    response = client.get("/products/999")
    assert response.status_code == 404