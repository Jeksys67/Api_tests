from services.university.models.grade_request import GradeRequest
from services.university.models.grade_statistics_response import GradeStatisticResponse
from utils.db_utils import get_all_grades
from utils.generate_grade import generate_grades, generate_grade


class TestGradeStatistics:

    def test_student_grade_statistics(self, university_service, create_student, create_teacher):
        grades = generate_grades(count=2)

        first_grade_request = GradeRequest(
            student_id=create_student.id,
            teacher_id=create_teacher.id,
            grade=grades[0])

        second_grade_request = GradeRequest(
            student_id=create_student.id,
            teacher_id=create_teacher.id,
            grade=grades[1])

        university_service.create_grade(
            grade_request=first_grade_request)

        university_service.create_grade(
            grade_request=second_grade_request)

        statistics_response = university_service.show_grade_statistics(
            student_id=create_student.id)

        expected_statistics = GradeStatisticResponse(
            count=len(grades),
            min=min(grades),
            max=max(grades),
            avg=sum(grades) / len(grades))

        assert statistics_response == expected_statistics, \
            (f"Wrong statistics, Actual: '{statistics_response}', "
             f"Expected: '{expected_statistics}'")

    def test_nonexistent_student_grade_statistics(self, university_service):
        nonexistent_student_id = -1

        statistics_response = university_service.show_grade_statistics(
            student_id=nonexistent_student_id)

        expected_statistics = GradeStatisticResponse(
            count=0,
            min=None,
            max=None,
            avg=None)

        assert statistics_response == expected_statistics, \
            (f"Wrong statistics, Actual: '{statistics_response}', "
             f"Expected: '{expected_statistics}'")

    def test_statistics_existing_student_nonexistent_teacher(self, university_service, create_student, create_teacher):
        grade_value = generate_grade()

        grade_request = GradeRequest(
            student_id=create_student.id,
            teacher_id=create_teacher.id,
            grade=grade_value)

        university_service.create_grade(
            grade_request=grade_request)

        statistics_response = university_service.show_grade_statistics(
            student_id=create_student.id,
            teacher_id=-1)

        expected_statistics = GradeStatisticResponse(
            count=0,
            min=None,
            max=None,
            avg=None)

        assert statistics_response == expected_statistics, \
            (f"Wrong statistics, Actual: '{statistics_response}', "
             f"Expected: '{expected_statistics}'")

    def test_statistics_existing_student_nonexistent_group(self, university_service, create_student, create_teacher):
        grade_value = generate_grade()

        grade_request = GradeRequest(
            student_id=create_student.id,
            teacher_id=create_teacher.id,
            grade=grade_value)

        university_service.create_grade(
            grade_request=grade_request)

        statistics_response = university_service.show_grade_statistics(
            student_id=create_student.id,
            group_id=-1)

        expected_statistics = GradeStatisticResponse(
            count=0,
            min=None,
            max=None,
            avg=None)

        assert statistics_response == expected_statistics, \
            (f"Wrong statistics, Actual: '{statistics_response}', "
             f"Expected: '{expected_statistics}'")

    def test_statistics_existing_teacher_nonexistent_group(self, university_service, create_student, create_teacher):
        grade_value = generate_grade()

        grade_request = GradeRequest(
            student_id=create_student.id,
            teacher_id=create_teacher.id,
            grade=grade_value)

        university_service.create_grade(
            grade_request=grade_request)

        statistics_response = university_service.show_grade_statistics(
            teacher_id=create_teacher.id,
            group_id=-1)

        expected_statistics = GradeStatisticResponse(
            count=0,
            min=None,
            max=None,
            avg=None)

        assert statistics_response == expected_statistics, \
            (f"Wrong statistics, Actual: '{statistics_response}', "
             f"Expected: '{expected_statistics}'")

    def test_statistics_existing_group_nonexistent_teacher(self, university_service, create_student,
                                                           create_teacher, create_group):
        grade_value = generate_grade()

        grade_request = GradeRequest(
            student_id=create_student.id,
            teacher_id=create_teacher.id,
            grade=grade_value)

        university_service.create_grade(
            grade_request=grade_request)

        statistics_response = university_service.show_grade_statistics(
            group_id=create_group.id,
            teacher_id=-1)

        expected_statistics = GradeStatisticResponse(
            count=0,
            min=None,
            max=None,
            avg=None)

        assert statistics_response == expected_statistics, \
            (f"Wrong statistics, Actual: '{statistics_response}', "
             f"Expected: '{expected_statistics}'")

    def test_grade_statistics_fractional_average(self, university_service, create_student, create_teacher):
        grades = [2, 3, 5]

        for grade in grades:
            grade_request = GradeRequest(
                student_id=create_student.id,
                teacher_id=create_teacher.id,
                grade=grade)

            university_service.create_grade(
                grade_request=grade_request)

        statistics_response = university_service.show_grade_statistics(
            student_id=create_student.id)

        expected_statistics = GradeStatisticResponse(
            count=len(grades),
            min=min(grades),
            max=max(grades),
            avg=sum(grades) / len(grades))

        assert statistics_response == expected_statistics, \
            (f"Wrong statistics, Actual: '{statistics_response}', "
             f"Expected: '{expected_statistics}'")

    def test_grade_statistics_without_params(self, university_service):
        grades = get_all_grades()

        statistics_response = university_service.show_grade_statistics()

        expected_statistics = GradeStatisticResponse(
            count=len(grades),
            min=min(grades),
            max=max(grades),
            avg=sum(grades) / len(grades))

        assert statistics_response == expected_statistics, \
            (f"Wrong statistics, Actual: '{statistics_response}', "
             f"Expected: '{expected_statistics}'")
