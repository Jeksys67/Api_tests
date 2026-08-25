import allure
import pytest
import requests.status_codes

from services.university.helpers.grade_helper import GradeHelper


@allure.epic("University")
@allure.feature("Grades")
class TestGradeContract:
    @allure.story("Create grade")
    @allure.title("Create grade with invalid value '{grade_value}'")
    @pytest.mark.parametrize(
        "grade_value, expected_status",
        [
            (-1, requests.status_codes.codes.unprocessable_entity),
            (6, requests.status_codes.codes.unprocessable_entity), ])
    def test_create_grade_boundary_values(self, authorized_university_api_utils, create_student,
                                          create_teacher, grade_value, expected_status):
        grade_helper = GradeHelper(api_utils=authorized_university_api_utils)

        with allure.step(f"Prepare grade data with value {grade_value}"):
            grade_data = {
                "student_id": create_student.id,
                "teacher_id": create_teacher.id,
                "grade": grade_value}

        with allure.step("Create grade"):
            response = grade_helper.post_grade(data=grade_data)

        with allure.step("Check response status code"):
            assert response.status_code == expected_status, \
                (f"Wrong status code, Actual: '{response.status_code}', "
                 f"Expected: '{expected_status}'")
