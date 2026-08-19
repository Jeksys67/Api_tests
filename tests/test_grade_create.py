import pytest


class TestGrade:

    def test_create_grade_for_student(self, create_grade, create_student):
        assert create_grade.student_id == create_student.id, \
            (f"Wrong student, Actual: '{create_grade.student_id}', "
             f"Expected: '{create_student.id}'")

    @pytest.mark.parametrize("grade_value", [0, 5])
    def test_create_grade_value(self, grade_factory, grade_value):
        grade_response = grade_factory(grade_value)

        assert grade_response.grade == grade_value, \
            (f"Wrong grade value, Actual: '{grade_response.grade}', "
             f"Expected: '{grade_value}'")
