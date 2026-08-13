import requests.status_codes
import random

from faker import Faker

from services.university.helpers.teacher_helper import TeacherHelper
from services.university.models.base_teacher import SubjectEnum

faker = Faker()


class TestTeacherContract:
    def test_create_teacher_authorized(self, authorized_university_api_utils):
        teacher_helper = TeacherHelper(api_utils=authorized_university_api_utils)
        teacher = {
            "first_name": faker.first_name(),
            "last_name": faker.last_name(),
            "subject": random.choice(list(SubjectEnum))
        }

        response = teacher_helper.post_teacher(teacher)

        assert response.status_code == requests.status_codes.codes.created, \
            (f"Wrong status code, Actual: '{response.status_code}', "
             f"Expected: '{requests.status_codes.codes.ok}'")
