import requests


class BaseService:

    def __init__(self, base_url):
        self.base_url = base_url.rstrip('/')

    def get(self, path, **kwargs):
        response = requests.get(f"{self.base_url}{path}", **kwargs)
        return response.status_code, response.json()

    def post(self, path, json=None, **kwargs):
        response = requests.post(f"{self.base_url}{path}", json=json, **kwargs)
        return response.status_code, response.json()

    def patch(self, path, json=None, **kwargs):
        response = requests.patch(f"{self.base_url}{path}", json=json, **kwargs)
        return response.status_code, response.json()

    def delete(self, path, json=None, **kwargs):
        response = requests.delete(f"{self.base_url}{path}", json=json, **kwargs)
        return response.status_code, response.json()
