import requests
import json
import logging

logger = logging.getLogger(__name__)


class FakeStoreAPIClient:
    base_url = "https://fakestoreapi.com/"
    
    def __init__(self):
        self.headers = {
            "Content-Type": "application/json"
        }  
  
    # Users API
    def get_request(self,endpoint):
        url = f"{self.base_url}/{endpoint}"
        print(f"GET URL:{url}")
        response = requests.get(url=url, headers=self.headers)
        self._log_request(response)
        return response
    
    def post_request(self,endpoint,data):
        url = f"{self.base_url}/{endpoint}"
        response = requests.post(url=url, headers=self.headers, json=data)
        self._log_request(response)
        return response
    
    def _log_request(self, response):
        req = response.request
        logging.info("====== REQUEST ======")
        logging.info(f"{req.method} {req.url}")
        logging.info(f"HEADERS: {req.headers}")
        logging.info(f"BODY   : {req.body}")
        logging.info("=====================")
    
    
    # Carts API
    
    def get_carts_request(self,endpoint):
        url = f"{self.base_url}/{endpoint}"
        response = requests.get(url=url, headers=self.headers)
        self._log_request(response)
        return response
    
    def update_carts(self,endpoint,data):
        url = f"{self.base_url}/{endpoint}"
        response = requests.put(url=url,headers=self.headers,json=data)
        self._log_request(response)
        return response
    
    # Products API
    
    def get_products(self,endpoint):
        url = f"{self.base_url}/{endpoint}"
        response = requests.get(url=url, headers=self.headers)
        self._log_request(response)
        return response
    
    def delete_products(self,endpoint):
        url = f"{self.base_url}/{endpoint}"
        response = requests.put(url=url,headers=self.headers)
        self._log_request(response)
        return response
    