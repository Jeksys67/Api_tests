import random

from faker import Faker

from services.university.models.base_student import DegreeEnum
from services.university.models.group_request import GroupRequest
from services.university.models.student_request import StudentRequest

faker = Faker()


class TestStudent:
    def test_student_create_authorized(self, university_service):
        group_request = GroupRequest(name=faker.name())

        group_response = university_service.create_group(
            group_request=group_request)

        student_request = StudentRequest(
            first_name=faker.first_name(),
            last_name=faker.last_name(),
            email=faker.email(),
            degree=random.choice(list(DegreeEnum)),
            phone=faker.numerify("+7##########"),
            group_id=group_response.id)

        student_response = university_service.create_student_user(
            student_request=student_request)

        assert student_response.group_id == group_response.id, \
            (f"Wrong group id, Actual: '{student_response.group_id}', "
             f"Expected: '{group_response.id}'")
