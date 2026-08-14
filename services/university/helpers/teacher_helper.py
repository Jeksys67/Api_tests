import requests

from services.general.helpers.base_helper import BaseHelper


class TeacherHelper(BaseHelper):
    BASE_ENDPOINT = "/teachers"

    CREATE_TEACHER_ENDPOINT = f"{BASE_ENDPOINT}/"
    GET_TEACHER_ENDPOINT = f"{BASE_ENDPOINT}/"

    def post_teacher(self, json: dict) -> requests.Response:
        response = self.api_utils.post(self.CREATE_TEACHER_ENDPOINT, json=json)
        return response

    def get_teacher(self, teacher_id: int) -> requests.Response:
        endpoint = f"{self.GET_TEACHER_ENDPOINT}{teacher_id}/"
        response = self.api_utils.get(endpoint)
        return response


