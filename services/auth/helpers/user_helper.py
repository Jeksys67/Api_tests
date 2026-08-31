import requests

from services.general.helpers.base_helper import BaseHelper


class UserHelper(BaseHelper):
    BASE_ENDPOINT = "/users"

    GET_ME_ENDPOINT = f"{BASE_ENDPOINT}/me/"

    def get_me(self) -> requests.Response:
        response = self.api_utils.get(self.GET_ME_ENDPOINT)
        return response
