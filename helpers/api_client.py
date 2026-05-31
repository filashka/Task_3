import requests

from data import API_URL
from locators.api_locators import ApiLocators


class StellarBurgersApi:
    def __init__(self, base_url=API_URL):
        self.base_url = base_url
        self.session = requests.Session()

    def _request(self, method, path, **kwargs):
        response = self.session.request(method, f"{self.base_url}{path}", timeout=20, **kwargs)
        response.raise_for_status()
        return response.json()

    def register_user(self, user):
        return self._request("POST", ApiLocators.REGISTER_USER, json=user)

    def login_user(self, email, password):
        return self._request("POST", ApiLocators.LOGIN_USER, json={"email": email, "password": password})

    def delete_user(self, access_token):
        response = self.session.delete(
            f"{self.base_url}{ApiLocators.DELETE_USER}",
            headers={"Authorization": access_token},
            timeout=20,
        )
        if response.status_code not in (200, 202, 204):
            response.raise_for_status()
        if not response.content:
            return {}
        return response.json()

    def reset_password(self, email):
        return self._request("POST", ApiLocators.RESET_PASSWORD, json={"email": email})

    def ingredients(self):
        return self._request("GET", ApiLocators.INGREDIENTS)["data"]

    def create_order(self, access_token, ingredient_ids):
        return self._request(
            "POST",
            ApiLocators.ORDERS,
            headers={"Authorization": access_token},
            json={"ingredients": ingredient_ids},
        )
