from services.university.models.grade_request import GradeRequest
from services.university.models.grade_statistics_request import GradeStatisticsRequest


class TestGradeStatistics:
    def test_student_grade_statistics(self, university_service, create_student, create_teacher, two_grades_values):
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

        university_service.create_grade(
            grade_request=first_grade_request
        )

        university_service.create_grade(
            grade_request=second_grade_request
        )

        statistics_request = GradeStatisticsRequest(
            student_id=create_student.id
        )

        statistics_response = university_service.show_grade_statistics(
            statistics_request=statistics_request
        )

        expected_count = len(two_grades_values)
        expected_min = min(two_grades_values)
        expected_max = max(two_grades_values)
        expected_avg = sum(two_grades_values) / len(two_grades_values)

        assert statistics_response.count == expected_count, \
            (f"Wrong count, Actual: '{statistics_response.count}', "
             f"Expected: '{expected_count}'")

        assert statistics_response.min == expected_min, \
            (f"Wrong min grade, Actual: '{statistics_response.min}', "
             f"Expected: '{expected_min}'")

        assert statistics_response.max == expected_max, \
            (f"Wrong max grade, Actual: '{statistics_response.max}', "
             f"Expected: '{expected_max}'")

        assert statistics_response.avg == expected_avg, \
            (f"Wrong average grade, Actual: '{statistics_response.avg}', "
             f"Expected: '{expected_avg}'")
