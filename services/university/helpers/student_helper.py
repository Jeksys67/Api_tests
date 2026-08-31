import requests

from services.general.helpers.base_helper import BaseHelper


class StudentHelper(BaseHelper):
    BASE_ENDPOINT = "/students/"

    def post_student(self, json: dict) -> requests.Response:
        response = self.api_utils.post(self.BASE_ENDPOINT, json=json)
        return response

    def delete_student(self, student_id: int) -> requests.Response:
        delete_endpoint = f"{self.BASE_ENDPOINT}{student_id}/"
        response = self.api_utils.delete(delete_endpoint)
        return response
