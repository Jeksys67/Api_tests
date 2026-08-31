import random

import allure
import requests.status_codes
from faker import Faker

from services.university.helpers.teacher_helper import TeacherHelper
from services.university.models.base_teacher import SubjectEnum

faker = Faker()


@allure.epic("University")
@allure.feature("Teachers")
class TestTeacherContract:
    @allure.story("Get teacher")
    @allure.title("Get existing teacher info")
    def test_teacher_get_info(self, authorized_university_api_utils, clean_university):
        teacher_helper = TeacherHelper(api_utils=authorized_university_api_utils)
        with allure.step("Prepare teacher data"):
            teacher = {
                "first_name": faker.first_name(),
                "last_name": faker.last_name(),
                "subject": random.choice(list(SubjectEnum))}

        with allure.step("Create teacher"):
            teacher_response = teacher_helper.post_teacher(json=teacher)
            teacher_id = teacher_response.json()["id"]

        with allure.step("Get teacher info"):
            response = teacher_helper.get_teacher(teacher_id=teacher_id)

        with allure.step("Check response status code"):
            assert response.status_code == requests.status_codes.codes.ok, \
                (f"Wrong status code, Actual: '{response.status_code}', "
                 f"Expected: '{requests.status_codes.codes.ok}'")
