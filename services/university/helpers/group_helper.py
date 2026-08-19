import requests

from services.general.helpers.base_helper import BaseHelper


class GroupHelper(BaseHelper):
    BASE_ENDPOINT = "/groups/"

    def post_group(self, json: dict) -> requests.Response:
        response = self.api_utils.post(self.BASE_ENDPOINT, json=json)
        return response

    def put_group(self, group_id: int, json: dict) -> requests.Response:
        put_endpoint = f"{self.BASE_ENDPOINT}{group_id}/"
        response = self.api_utils.put(put_endpoint, json=json)
        return response

    def delete_group(self, group_id: int) -> requests.Response:
        delete_endpoint = f"{self.BASE_ENDPOINT}{group_id}/"
        response = self.api_utils.delete(delete_endpoint)
        return response
