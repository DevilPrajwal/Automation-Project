import pytest
import time
from utils.api_client import FakeStoreAPIClient

@pytest.fixture(scope="module")
def api_client():
    return FakeStoreAPIClient()

user_id = str(int(time.time() * 1000))

def test_get_users(api_client):
    response = api_client.get_request("users")
    print(response.json())
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_add_users(api_client):
    user_data = {
            "id": user_id,
            "username": "Jax",
            "email": "parkarjax@infosofts.com",
            "password": "J@ax#inTwL90"
    }
    response = api_client.post_request("users",user_data)
    print(response.json())
    assert response.status_code == 201

def test_get_carts(api_client):
    response = api_client.get_carts_request("carts")
    print(response.json())
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_update_carts(api_client):
    cart_id = 1
    carts_data = {
  "id": 1,
  "userId": 2,
  "products": [
    {
      "id": 1,
      "title": "Boat power bank",
      "price": 1799,
      "description": "Blue power bank with 20000mAh battery",
      "category": "Electonics",
      "image": "https://tse4.mm.bing.net/th/id/OIP.baZ4nChrEpoJAUNuf_pEEAHaHa?rs=1&pid=ImgDetMain&o=7&rm=3"
    }
  ]
}
    response = api_client.update_carts(f"carts/{cart_id}",carts_data)
    print(response.json())
    assert response.status_code == 200
    
def test_get_products(api_client):
    response = api_client.get_products("products")
    print(response.json())
    assert response.status_code == 200

def test_delete_products(api_client):
    product_id = 2
    response = api_client.delete_products(f"products/{product_id}")
    print(response.json())
    assert response.status_code == 200