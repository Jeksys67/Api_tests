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
        response = self.api_utils.delete(self.build_endpoint(self.DELETE_STUDENT_ENDPOINT, student_id))
        return response
