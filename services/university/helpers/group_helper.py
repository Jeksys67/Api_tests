import requests

from services.general.helpers.base_helper import BaseHelper


class GroupHelper(BaseHelper):
    BASE_ENDPOINT = "/groups"

    CREATE_GROUP_ENDPOINT = f"{BASE_ENDPOINT}/"
    UPDATE_GROUP_ENDPOINT = f"{BASE_ENDPOINT}/"

    def post_group(self, json: dict) -> requests.Response:
        response = self.api_utils.post(self.CREATE_GROUP_ENDPOINT, json=json)
        return response

    def put_group(self, group_id: int, json: dict) -> requests.Response:
        endpoint = f"{self.UPDATE_GROUP_ENDPOINT}{group_id}/"
        response = self.api_utils.put(endpoint, json=json)
        return response
