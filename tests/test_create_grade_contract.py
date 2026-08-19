import pytest
import requests.status_codes

from services.university.helpers.grade_helper import GradeHelper


class TestGradeContract:
    @pytest.mark.parametrize(
        "grade_value, expected_status",
        [
            (-1, requests.status_codes.codes.unprocessable_entity),
            (6, requests.status_codes.codes.unprocessable_entity), ])
    def test_create_grade_boundary_values(self, authorized_university_api_utils, create_student,
                                          create_teacher, grade_value, expected_status):
        grade_helper = GradeHelper(api_utils=authorized_university_api_utils)

        grade_data = {
            "student_id": create_student.id,
            "teacher_id": create_teacher.id,
            "grade": grade_value}

        response = grade_helper.post_grade(data=grade_data)

        assert response.status_code == expected_status, \
            (f"Wrong status code, Actual: '{response.status_code}', "
             f"Expected: '{expected_status}'")
