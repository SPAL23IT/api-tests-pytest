import json
import pytest
from jsonschema import validate


def test_get_products_return_not_empty_list(api_client):
    response = api_client.get_products()
    data = response.json()

    assert response.status_code == 200
    assert isinstance(data, list)
    assert len(data) > 0


def test_get_product_return_correct_id(api_client):
    response = api_client.get_product(1)
    product = response.json()

    assert response.status_code == 200
    assert product["id"] == 1

@pytest.mark.parametrize("product_id", [1, 2, 9999])
def test_get_product_various_ids(api_client, product_id):
    response = api_client.get_product(product_id)

    assert response.status_code in [200, 404]

def test_product_schema_validation(api_client):
    response = api_client.get_product(1)
    product = response.json()

    with open("schemas/product_schema.json") as file:

        schema = json.load(file)

    validate(instance=product, schema=schema)


@pytest.mark.parametrize(
    "payload, expected_status",
    [
        (
            {
                "title": "valid product",
                "price": 10.99,
                "category": "electronics"
            },
            201
        ),
        (
            {
                "title": "negative price",
                "price": -5,
                "category": "electronics"
            },
            201  # FakeStore is FAKE and it is not validating. Return "201"  EXPECTED FAIL
        ),
    ]
)
def test_create_product_parametrized(api_client, payload, expected_status):
    response = api_client.create_product(payload)
    assert response.status_code == expected_status








