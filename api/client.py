import requests
import logging

logger = logging.getLogger(__name__)

class Api_client:
    BASE_URL = "https://fakestoreapi.com"





    def get_products(self):


        response = requests.get(f"{self.BASE_URL}/products", timeout=5)
        logger.info(f"GET /products -> {response.status_code}")

        return response


    def get_product(self, product_id: int):
        response = requests.get(f"{self.BASE_URL}/products/{product_id}", timeout=5)
        logger.info(f"GET /products/{product_id} -> {response.status_code}")
        return response


    def create_product(self, payload: dict):
        response = requests.post(
            f"{self.BASE_URL}/products",
            json=payload,
            timeout=5
        )
        logger.info(f"POST /products payload={payload} -> {response.status_code}")

        return response
