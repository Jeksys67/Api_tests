import requests

from services.general.helpers.base_helper import BaseHelper


class TeacherHelper(BaseHelper):
    BASE_ENDPOINT = "/teachers/"

    def post_teacher(self, json: dict) -> requests.Response:
        response = self.api_utils.post(self.BASE_ENDPOINT, json=json)
        return response

    def get_teacher(self, teacher_id: int) -> requests.Response:
        get_endpoint = f"{self.BASE_ENDPOINT}{teacher_id}/"
        response = self.api_utils.get(get_endpoint)
        return response

    def delete_teacher(self, teacher_id: int) -> requests.Response:
        delete_endpoint = f"{self.BASE_ENDPOINT}{teacher_id}/"
        response = self.api_utils.delete(delete_endpoint)
        return response