import requests

from services.general.helpers.base_helper import BaseHelper


class GradeHelper(BaseHelper):
    BASE_ENDPOINT = "/grades/"

    CREATE_GRADE_ENDPOINT = f"{BASE_ENDPOINT}"
    GET_GRADES_STATS_ENDPOINT = f"{BASE_ENDPOINT}stats/"

    def post_grade(self, data: dict) -> requests.Response:
        response = self.api_utils.post(self.CREATE_GRADE_ENDPOINT, data=data)
        return response

    def get_grade_stats(self, student_id: int | None = None,
                        teacher_id: int | None = None,
                        group_id: int | None = None) -> requests.Response:
        params = {
            "student_id": student_id,
            "teacher_id": teacher_id,
            "group_id": group_id}
        response = self.api_utils.get(self.GET_GRADES_STATS_ENDPOINT, params=params)
        return response

    def delete_grade(self, grade_id: int) -> requests.Response:
        delete_endpoint = f"{self.BASE_ENDPOINT}{grade_id}/"
        response = self.api_utils.delete(delete_endpoint)
        return response
