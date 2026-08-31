import allure
import pytest


@allure.epic("University")
@allure.feature("Grades")
class TestGrade:
    @allure.story("Create grade")
    @allure.title("Create grade for student")
    def test_create_grade_for_student(self, create_grade, create_student):
        with allure.step("Check grade belongs to student"):
            assert create_grade.student_id == create_student.id, \
                (f"Wrong student, Actual: '{create_grade.student_id}', "
                 f"Expected: '{create_student.id}'")

    @allure.story("Create grade")
    @allure.title("Create grade with value {grade_value}")
    @pytest.mark.parametrize("grade_value", [0, 5])
    def test_create_grade_value(self, grade_factory, grade_value):
        with allure.step(f"Create grade with value {grade_value}"):
            grade_response = grade_factory(grade_value)

        with allure.step("Check grade value"):
            assert grade_response.grade == grade_value, \
                (f"Wrong grade value, Actual: '{grade_response.grade}', "
                 f"Expected: '{grade_value}'")
