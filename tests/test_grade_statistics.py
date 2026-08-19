from services.university.models.grade_statistics_response import GradeStatisticResponse
from test_tools.soft_assert import SoftAssert
from utils.generate_value import generate_grade_values


class TestGradeStatistics:

    def test_student_grade_statistics(self, university_service, create_student, grade_factory):
        grades = generate_grade_values(count=2)

        for grade in grades:
            grade_factory(grade)

        statistics_response = university_service.get_grade_statistics(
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

        statistics_response = university_service.get_grade_statistics(
            student_id=nonexistent_student_id)

        expected_statistics = GradeStatisticResponse(
            count=0,
            min=None,
            max=None,
            avg=None)

        assert statistics_response == expected_statistics, \
            (f"Wrong statistics, Actual: '{statistics_response}', "
             f"Expected: '{expected_statistics}'")

    def test_statistics_existing_student_nonexistent_teacher(self, university_service, create_student, grade_factory):
        grade_factory(generate_grade_values()[0])

        statistics_response = university_service.get_grade_statistics(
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

    def test_statistics_existing_student_nonexistent_group(self, university_service, create_student, grade_factory):
        grade_factory(generate_grade_values()[0])

        statistics_response = university_service.get_grade_statistics(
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

    def test_statistics_existing_teacher_nonexistent_group(self, university_service, create_teacher, grade_factory):
        grade_factory(generate_grade_values()[0])

        statistics_response = university_service.get_grade_statistics(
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
                                                           create_group, grade_factory):
        grade_factory(generate_grade_values()[0])

        statistics_response = university_service.get_grade_statistics(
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

    def test_grade_statistics_fractional_average(self, university_service, create_student, grade_factory):
        grades = [2, 3, 5]

        for grade in grades:
            grade_factory(grade)

        statistics_response = university_service.get_grade_statistics(
            student_id=create_student.id)

        expected_statistics = GradeStatisticResponse(
            count=len(grades),
            min=min(grades),
            max=max(grades),
            avg=sum(grades) / len(grades))

        assert statistics_response == expected_statistics, \
            (f"Wrong statistics, Actual: '{statistics_response}', "
             f"Expected: '{expected_statistics}'")

    def test_statistics_by_student_and_teacher(self, university_service, create_student, create_teacher, grade_factory):
        grades = generate_grade_values(count=2)

        for grade in grades:
            grade_factory(grade)

        statistics_response = university_service.get_grade_statistics(
            student_id=create_student.id,
            teacher_id=create_teacher.id)

        expected_statistics = GradeStatisticResponse(
            count=len(grades),
            min=min(grades),
            max=max(grades),
            avg=sum(grades) / len(grades))

        assert statistics_response == expected_statistics, \
            (f"Wrong statistics, Actual: '{statistics_response}', "
             f"Expected: '{expected_statistics}'")

    def test_grade_statistics_for_multiple_grades(self, university_service, create_student, grade_factory):
        grades = [1, 2, 4, 5]

        for grade in grades:
            grade_factory(grade)

        statistics_response = university_service.get_grade_statistics(student_id=create_student.id)

        expected_statistics = GradeStatisticResponse(
            count=4,
            min=1,
            max=5,
            avg=3.0)

        assert statistics_response == expected_statistics, \
            (f"Wrong statistics, Actual: '{statistics_response}', "
             f"Expected: '{expected_statistics}'")

    def test_grade_statistics_soft_assert(self, university_service, create_student, grade_factory):
        grades = [1, 2, 3, 4, 5]
        for grade in grades:
            grade_factory(grade)

        statistics_response = university_service.get_grade_statistics(student_id=create_student.id)

        soft_assert = SoftAssert()

        soft_assert.equal(statistics_response.count, len(grades),
                          "Wrong count")
        soft_assert.equal(statistics_response.min, min(grades),
                          "Wrong min grade")
        soft_assert.equal(statistics_response.max, max(grades),
                          "Wrong max grade")
        soft_assert.equal(statistics_response.avg, sum(grades)/len(grades),
                          "Wrong avg grade")
        soft_assert.assert_all()
