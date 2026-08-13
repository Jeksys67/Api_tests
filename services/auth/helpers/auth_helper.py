import requests

from services.general.helpers.base_helper import BaseHelper


class AuthHelper(BaseHelper):
    BASE_ENDPOINT = "/auth"
    REGISTER_ENDPOINT = f"{BASE_ENDPOINT}/register/"
    LOGIN_ENDPOINT = f"{BASE_ENDPOINT}/login/"

    def post_register(self, data: dict) -> requests.Response:
        response = self.api_utils.post(self.REGISTER_ENDPOINT, data=data)
        return response

    def post_login(self, data: dict) -> requests.Response:
        response = self.api_utils.post(self.LOGIN_ENDPOINT, data=data)
        return response
