import random

import requests.status_codes
from faker import Faker

from services.university.helpers.teacher_helper import TeacherHelper
from services.university.models.base_teacher import SubjectEnum

faker = Faker()


class TestTeacherContract:
    def test_teacher_get_info(self, authorized_university_api_utils, clean_university):
        teacher_helper = TeacherHelper(api_utils=authorized_university_api_utils)
        teacher = {
            "first_name": faker.first_name(),
            "last_name": faker.last_name(),
            "subject": random.choice(list(SubjectEnum))}

        teacher_response = teacher_helper.post_teacher(json=teacher)

        teacher_id = teacher_response.json()["id"]
        response = teacher_helper.get_teacher(teacher_id=teacher_id)

        assert response.status_code == requests.status_codes.codes.ok, \
            (f"Wrong status code, Actual: '{response.status_code}', "
             f"Expected: '{requests.status_codes.codes.ok}'")
