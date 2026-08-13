import pytest

from services.university.models.grade_request import GradeRequest


class TestGrade:
    @pytest.mark.parametrize("grade_value", [1, 2, 3, 4, 5])
    def test_create_grade(self, university_service, create_student, create_teacher, grade_value):
        grade_request = GradeRequest(
            student_id=create_student.id,
            teacher_id=create_teacher.id,
            grade=grade_value
        )
        grade_response = university_service.create_grade(
            grade_request=grade_request)

        assert grade_response.student_id == create_student.id, \
            (f"Wrong student, Actual: '{grade_response.student_id}', "
             f"Expected: '{create_student.id}'")

        assert grade_response.teacher_id == create_teacher.id, \
            (f"Wrong teacher, Actual: '{grade_response.teacher_id}', "
             f"Expected: '{create_teacher.id}'")

        assert grade_response.grade == grade_value, \
            (f"Wrong grade value, Actual: '{grade_response.grade}', "
             f"Expected: '{grade_value}'")

    def test_put_two_grades_once(self, university_service, create_student, create_teacher, two_grades_values):
        first_grade = two_grades_values[0]
        second_grade = two_grades_values[1]

        first_grade_request = GradeRequest(
            student_id=create_student.id,
            teacher_id=create_teacher.id,
            grade=first_grade
        )

        second_grade_request = GradeRequest(
            student_id=create_student.id,
            teacher_id=create_teacher.id,
            grade=second_grade
        )

        first_response = university_service.create_grade(
            grade_request=first_grade_request
        )
        second_response = university_service.create_grade(
            grade_request=second_grade_request
        )

        assert first_response.student_id == create_student.id, \
            (f"Wrong student, Actual: '{first_response.student_id}', "
             f"Expected: '{create_student.id}'")

        assert second_response.student_id == create_student.id, \
            (f"Wrong student, Actual: '{second_response.student_id}', "
             f"Expected: '{create_student.id}'")

        assert first_response.grade == first_grade, \
            (f"Wrong first grade, Actual: '{first_response.grade}', "
             f"Expected: '{first_grade}'")

        assert second_response.grade == second_grade, \
            (f"Wrong second grade, Actual: '{second_response.grade}', "
             f"Expected: '{second_grade}'")
