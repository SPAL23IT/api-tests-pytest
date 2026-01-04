import pytest
from api.client import Api_client

@pytest.fixture(scope='session')
def api_client():
    return Api_client()

@pytest.fixture
def created_product(api_client):
    payload = {
        "title": "fixture product",
        "price": 99.99,
        "category": "electronics"
    }

    response = api_client.create_product(payload)
    product = response.json()

    yield product   # 👈 tu test dostaje product

    print(f"[TEARDOWN] product id={product['id']}")
