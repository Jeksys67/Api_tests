import requests

from services.general.helpers.base_helper import BaseHelper


class StudentHelper(BaseHelper):
    BASE_ENDPOINT = "/students"

    CREATE_STUDENT_ENDPOINT = f"{BASE_ENDPOINT}/"
    DELETE_STUDENT_ENDPOINT = f"{BASE_ENDPOINT}/"

    def post_student(self, json: dict) -> requests.Response:
        response = self.api_utils.post(self.CREATE_STUDENT_ENDPOINT, json=json)
        return response

    def delete_student(self, student_id: int) -> requests.Response:
        endpoint = f"{self.DELETE_STUDENT_ENDPOINT}{student_id}/"
        response = self.api_utils.delete(endpoint)
        return response
