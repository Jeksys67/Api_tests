import allure

from services.university.models.grade_statistics_response import GradeStatisticResponse
from utils.generate_value import generate_grade_values
from utils.soft_assert import SoftAssert


@allure.epic("University")
@allure.feature("Grade statistics")
class TestGradeStatistics:
    @allure.story("Statistics by student")
    @allure.title("Get grade statistics for student")
    def test_student_grade_statistics(self, university_service, create_student, grade_factory):
        grades = generate_grade_values(count=2)

        with allure.step("Create grades for student"):
            for grade in grades:
                grade_factory(grade)

        with allure.step("Get grade statistics by student"):
            statistics_response = university_service.get_grade_statistics(student_id=create_student.id)

        with allure.step("Build expected grade statistics"):
            expected_statistics = GradeStatisticResponse(
                count=len(grades),
                min=min(grades),
                max=max(grades),
                avg=sum(grades) / len(grades), )

        with allure.step("Check grade statistics"):
            assert statistics_response == expected_statistics, \
                (f"Wrong statistics, Actual: '{statistics_response}', "
                 f"Expected: '{expected_statistics}'")

    @allure.story("Statistics by student")
    @allure.title("Get grade statistics for nonexistent student")
    def test_nonexistent_student_grade_statistics(self, university_service):
        nonexistent_student_id = -1

        with allure.step("Get grade statistics for nonexistent student"):
            statistics_response = university_service.get_grade_statistics(
                student_id=nonexistent_student_id)

        with allure.step("Build expected empty statistics"):
            expected_statistics = GradeStatisticResponse(
                count=0,
                min=None,
                max=None,
                avg=None, )

        with allure.step("Check empty grade statistics"):
            assert statistics_response == expected_statistics, \
                (f"Wrong statistics, Actual: '{statistics_response}', "
                 f"Expected: '{expected_statistics}'")

    @allure.story("Statistics filtering")
    @allure.title("Get statistics for existing student and nonexistent teacher")
    def test_statistics_existing_student_nonexistent_teacher(self, university_service, create_student, grade_factory):
        with allure.step("Create grade for existing student"):
            grade_factory(generate_grade_values()[0])

        with allure.step("Get statistics by existing student and nonexistent teacher"):
            statistics_response = university_service.get_grade_statistics(
                student_id=create_student.id,
                teacher_id=-1)

        with allure.step("Build expected empty statistics"):
            expected_statistics = GradeStatisticResponse(
                count=0,
                min=None,
                max=None,
                avg=None, )

        with allure.step("Check empty grade statistics"):
            assert statistics_response == expected_statistics, \
                (f"Wrong statistics, Actual: '{statistics_response}', "
                 f"Expected: '{expected_statistics}'")

    @allure.story("Statistics filtering")
    @allure.title("Get statistics for existing student and nonexistent group")
    def test_statistics_existing_student_nonexistent_group(self, university_service, create_student, grade_factory):
        with allure.step("Create grade for existing student"):
            grade_factory(generate_grade_values()[0])

        with allure.step("Get statistics by existing student and nonexistent group"):
            statistics_response = university_service.get_grade_statistics(
                student_id=create_student.id,
                group_id=-1)

        with allure.step("Build expected empty statistics"):
            expected_statistics = GradeStatisticResponse(
                count=0,
                min=None,
                max=None,
                avg=None, )

        with allure.step("Check empty grade statistics"):
            assert statistics_response == expected_statistics, \
                (f"Wrong statistics, Actual: '{statistics_response}', "
                 f"Expected: '{expected_statistics}'")

    @allure.story("Statistics filtering")
    @allure.title("Get statistics for existing teacher and nonexistent group")
    def test_statistics_existing_teacher_nonexistent_group(self, university_service, create_teacher, grade_factory):
        with allure.step("Create grade for existing teacher"):
            grade_factory(generate_grade_values()[0])

        with allure.step("Get statistics by existing teacher and nonexistent group"):
            statistics_response = university_service.get_grade_statistics(
                teacher_id=create_teacher.id,
                group_id=-1, )

        with allure.step("Build expected empty statistics"):
            expected_statistics = GradeStatisticResponse(
                count=0,
                min=None,
                max=None,
                avg=None, )

        with allure.step("Check empty grade statistics"):
            assert statistics_response == expected_statistics, \
                (f"Wrong statistics, Actual: '{statistics_response}', "
                 f"Expected: '{expected_statistics}'")

    @allure.story("Statistics filtering")
    @allure.title("Get statistics for existing group and nonexistent teacher")
    def test_statistics_existing_group_nonexistent_teacher(self, university_service, create_student,
                                                           create_group, grade_factory):
        with allure.step("Create grade for existing group"):
            grade_factory(generate_grade_values()[0])

        with allure.step("Get statistics by existing group and nonexistent teacher"):
            statistics_response = university_service.get_grade_statistics(
                group_id=create_group.id,
                teacher_id=-1,)

        with allure.step("Build expected empty statistics"):
            expected_statistics = GradeStatisticResponse(
                count=0,
                min=None,
                max=None,
                avg=None,)

        with allure.step("Check empty grade statistics"):
            assert statistics_response == expected_statistics, \
                (f"Wrong statistics, Actual: '{statistics_response}', "
                 f"Expected: '{expected_statistics}'")

    @allure.story("Statistics calculation")
    @allure.title("Calculate fractional average grade")
    def test_grade_statistics_fractional_average(self, university_service, create_student, grade_factory):
        grades = [2, 3, 5]

        with allure.step("Create grades"):
            for grade in grades:
                grade_factory(grade)

        with allure.step("Get grade statistics for student"):
            statistics_response = university_service.get_grade_statistics(student_id=create_student.id)

        expected_average = sum(grades) / len(grades)

        with allure.step("Check fractional average"):
            assert statistics_response.avg == expected_average, \
                (f"Wrong average, Actual: '{statistics_response.avg}', "
                 f"Expected: '{expected_average}'")

    @allure.story("Statistics filtering")
    @allure.title("Get statistics by student and teacher")
    def test_statistics_by_student_and_teacher(self, university_service, create_student, create_teacher, grade_factory):
        grades = generate_grade_values(count=2)

        with allure.step("Create grades"):
            for grade in grades:
                grade_factory(grade)

        with allure.step("Get statistics by student and teacher"):
            statistics_response = university_service.get_grade_statistics(
                student_id=create_student.id,
                teacher_id=create_teacher.id)

        with allure.step("Build expected statistics"):
            expected_statistics = GradeStatisticResponse(
                count=len(grades),
                min=min(grades),
                max=max(grades),
                avg=sum(grades) / len(grades))

        with allure.step("Check grade statistics"):
            assert statistics_response == expected_statistics, \
                (f"Wrong statistics, Actual: '{statistics_response}', "
                 f"Expected: '{expected_statistics}'")

    @allure.story("Statistics calculation")
    @allure.title("Calculate statistics for multiple grades")
    def test_grade_statistics_for_multiple_grades(self, university_service, create_student, grade_factory):
        grades = [1, 2, 4, 5]

        with allure.step("Create multiple grades"):
            for grade in grades:
                grade_factory(grade)

        with allure.step("Get grade statistics for student"):
            statistics_response = university_service.get_grade_statistics(student_id=create_student.id)

        with allure.step("Build expected statistics"):
            expected_statistics = GradeStatisticResponse(
                count=4,
                min=1,
                max=5,
                avg=3.0)

        with allure.step("Check statistics for multiple grades"):
            assert statistics_response == expected_statistics, \
                (f"Wrong statistics, Actual: '{statistics_response}', "
                 f"Expected: '{expected_statistics}'")

    @allure.story("Statistics calculation")
    @allure.title("Check all grade statistics fields")
    def test_grade_statistics_soft_assert(self, university_service, create_student, grade_factory):
        grades = [1, 2, 3, 4, 5]
        with allure.step("Create grades"):
            for grade in grades:
                grade_factory(grade)

        with allure.step("Get grade statistics for student"):
            statistics_response = university_service.get_grade_statistics(
                student_id=create_student.id
            )

        with allure.step("Check all statistics fields"):
            soft_assert = SoftAssert()

            soft_assert.equal(statistics_response.count, len(grades),"Wrong count")

            soft_assert.equal(statistics_response.min, min(grades),"Wrong min grade")

            soft_assert.equal(statistics_response.max, max(grades),"Wrong max grade")

            soft_assert.equal(statistics_response.avg, sum(grades) / len(grades),"Wrong avg grade")

            soft_assert.assert_all()
