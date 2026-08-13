import random

import pytest

from logger.logger import Logger
from services.auth.auth_service import AuthService
from services.auth.models.login_request import LoginRequest
from services.auth.models.register_request import RegisterRequest
from services.university.models.base_student import DegreeEnum
from services.university.models.base_teacher import SubjectEnum
from services.university.models.group_request import GroupRequest
from services.university.models.student_request import StudentRequest
from services.university.models.teacher_request import TeacherRequest
from services.university.university_service import UniversityService
from utils.api_utils import ApiUtils
from faker import Faker

faker = Faker()


@pytest.fixture(scope="function", autouse=False)
def auth_api_utils_anonym():
    api_utils = ApiUtils(url=AuthService.SERVICE_URL)
    return api_utils


@pytest.fixture(scope="function", autouse=False)
def university_api_utils_anonym():
    api_utils = ApiUtils(url=UniversityService.SERVICE_URL)
    return api_utils


@pytest.fixture(scope="function", autouse=False)
def access_token(auth_api_utils_anonym):
    auth_service = AuthService(auth_api_utils_anonym)
    username = faker.user_name()
    password = faker.password(length=30,
                              special_chars=True,
                              digits=True,
                              upper_case=True,
                              lower_case=True)

    Logger.info("Register user")
    auth_service.register_user(register_request=RegisterRequest(
        username=username,
        password=password,
        password_repeat=password,
        email=faker.email()))

    Logger.info("Login user")
    login_response = auth_service.login_user(login_request=LoginRequest(
        username=username,
        password=password))
    return login_response.access_token


@pytest.fixture(scope="function", autouse=False)
def authorized_auth_api_utils(access_token):
    api_utils = ApiUtils(url=AuthService.SERVICE_URL, headers={"Authorization": f"Bearer {access_token}"})
    return api_utils


@pytest.fixture(scope="function", autouse=False)
def authorized_university_api_utils(access_token):
    api_utils = ApiUtils(url=UniversityService.SERVICE_URL, headers={"Authorization": f"Bearer {access_token}"})
    return api_utils


@pytest.fixture(scope="function", autouse=False)
def create_group(university_service):
    Logger.info("Create group")
    group = GroupRequest(name=faker.name())
    return university_service.create_group(group_request=group)


@pytest.fixture(scope="function", autouse=False)
def create_student(university_service, create_group, ):
    Logger.info("Create student")
    student = StudentRequest(
        first_name=faker.first_name(),
        last_name=faker.last_name(),
        email=faker.email(),
        degree=random.choice(list(DegreeEnum)),
        phone=faker.numerify("+7##########"),
        group_id=create_group.id,
    )
    return university_service.create_student_user(student_request=student)


@pytest.fixture(scope="function", autouse=False)
def university_service(authorized_university_api_utils):
    return UniversityService(api_utils=authorized_university_api_utils)


@pytest.fixture(scope="function", autouse=False)
def create_teacher(university_service):
    Logger.info("Create teacher")
    teacher = TeacherRequest(
        first_name=faker.first_name(),
        last_name=faker.last_name(),
        subject=random.choice(list(SubjectEnum))
    )
    return university_service.create_teacher_user(teacher_request=teacher)


@pytest.fixture(scope="function", autouse=False)
def two_grades_values():
    return random.sample(range(1, 6), 2)
