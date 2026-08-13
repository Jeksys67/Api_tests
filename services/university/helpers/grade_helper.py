import requests

from services.general.helpers.base_helper import BaseHelper


class GradeHelper(BaseHelper):
    BASE_ENDPOINT = "/grades"

    CREATE_GRADE_ENDPOINT = f"{BASE_ENDPOINT}/"
    GET_GRADES_STATS_ENDPOINT = f"{BASE_ENDPOINT}/stats/"

    def post_grade(self, data: dict) -> requests.Response:
        response = self.api_utils.post(self.CREATE_GRADE_ENDPOINT, data=data)
        return response

    def get_grade_stats(self, params: dict) -> requests.Response:
        response = self.api_utils.get(self.GET_GRADES_STATS_ENDPOINT, params=params)
        return response
