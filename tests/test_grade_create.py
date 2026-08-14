import pytest

from services.university.models.grade_request import GradeRequest
from utils.generate_grade import generate_grade


class TestGrade:

    def test_create_grade_for_student(self, university_service, create_student, create_teacher):
        grade_value = generate_grade()

        grade_request = GradeRequest(
            student_id=create_student.id,
            teacher_id=create_teacher.id,
            grade=grade_value)

        grade_response = university_service.create_grade(
            grade_request=grade_request)

        assert grade_response.student_id == create_student.id, \
            (f"Wrong student, Actual: '{grade_response.student_id}', "
             f"Expected: '{create_student.id}'")

    @pytest.mark.parametrize("grade_value", [1, 2, 3, 4, 5])
    def test_create_grade_value(self, university_service, create_student, create_teacher, grade_value):
        grade_request = GradeRequest(
            student_id=create_student.id,
            teacher_id=create_teacher.id,
            grade=grade_value)

        grade_response = university_service.create_grade(
            grade_request=grade_request)

        assert grade_response.grade == grade_value, \
            (f"Wrong grade value, Actual: '{grade_response.grade}', "
             f"Expected: '{grade_value}'")
