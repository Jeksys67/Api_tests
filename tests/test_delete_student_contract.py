import random

import requests.status_codes
from faker import Faker

from services.university.helpers.group_helper import GroupHelper
from services.university.helpers.student_helper import StudentHelper
from services.university.models.base_student import DegreeEnum

faker = Faker()


class TestStudentDeleteContract:
    def test_student_delete(self, authorized_university_api_utils, clean_university):
        group_helper = GroupHelper(api_utils=authorized_university_api_utils)
        student_helper = StudentHelper(api_utils=authorized_university_api_utils)

        group = {"name": faker.name()}

        group_response = group_helper.post_group(json=group)
        group_id = group_response.json()["id"]

        student = {
            "first_name": faker.first_name(),
            "last_name": faker.last_name(),
            "email": faker.email(),
            "degree": random.choice(list(DegreeEnum)),
            "phone": faker.numerify("+7##########"),
            "group_id": group_id}

        student_response = student_helper.post_student(json=student)
        student_id = student_response.json()["id"]

        delete_response = student_helper.delete_student(student_id=student_id)

        assert delete_response.status_code == requests.status_codes.codes.ok, \
            (f"Wrong status code, Actual: '{delete_response.status_code}', "
             f"Expected: '{requests.status_codes.codes.ok}'")
