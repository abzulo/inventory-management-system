import pytest
from app import app


@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200


def test_get_inventory(client):
    response = client.get("/inventory")

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


def test_add_product(client):
    new_product = {
        "barcode": "123456789",
        "product_name": "Test Product",
        "brand": "Test Brand",
        "price": 9.99,
        "stock": 20,
        "ingredients": "Water"
    }

    response = client.post("/inventory", json=new_product)

    assert response.status_code == 201
    assert response.get_json()["product_name"] == "Test Product"


def test_get_single_product(client):
    response = client.get("/inventory/1")

    assert response.status_code == 200


def test_update_product(client):
    response = client.patch(
        "/inventory/1",
        json={
            "stock": 100
        }
    )

    assert response.status_code == 200
    assert response.get_json()["stock"] == 100


def test_delete_product(client):
    response = client.delete("/inventory/1")

    assert response.status_code == 200