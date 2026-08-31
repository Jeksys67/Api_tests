import random

import allure
from faker import Faker

from services.university.models.base_student import DegreeEnum
from services.university.models.group_request import GroupRequest
from services.university.models.student_request import StudentRequest

faker = Faker()


@allure.epic("University")
@allure.feature("Students")
class TestStudent:
    @allure.story("Create student")
    @allure.title("Create student as authorized user")
    def test_student_create_authorized(self, university_service, clean_university):
        with allure.step("Create group"):
            group_response = university_service.create_group(group_request=GroupRequest(name=faker.name()))

        with allure.step("Prepare student data"):
            student_request = StudentRequest(
                first_name=faker.first_name(),
                last_name=faker.last_name(),
                email=faker.email(),
                degree=random.choice(list(DegreeEnum)),
                phone=faker.numerify("+7##########"),
                group_id=group_response.id)

        with allure.step("Create student"):
            student_response = university_service.create_student_user(student_request=student_request)

        with allure.step("Check student group"):
            assert student_response.group_id == group_response.id, \
                (f"Wrong group id, Actual: '{student_response.group_id}', "
                 f"Expected: '{group_response.id}'")
