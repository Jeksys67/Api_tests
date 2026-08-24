import random
import time

import pytest
import requests
from faker import Faker

from logger.logger import Logger
from services.auth.auth_service import AuthService
from services.auth.models.login_request import LoginRequest
from services.auth.models.register_request import RegisterRequest
from services.university.models.base_student import DegreeEnum
from services.university.models.base_teacher import SubjectEnum
from services.university.models.grade_request import GradeRequest
from services.university.models.group_request import GroupRequest
from services.university.models.student_request import StudentRequest
from services.university.models.teacher_request import TeacherRequest
from services.university.university_service import UniversityService
from utils.api_utils import ApiUtils
from utils.db_utils import clear_university_db
from utils.generate_value import generate_grade_values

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
    group_request = GroupRequest(name=faker.name())
    group = university_service.create_group(group_request=group_request)

    yield group

    Logger.info("Cleanup group")
    university_service.delete_group(group_id=group.id)


@pytest.fixture(scope="function", autouse=False)
def create_student(university_service, create_group, ):
    Logger.info("Create student")
    student_request = StudentRequest(
        first_name=faker.first_name(),
        last_name=faker.last_name(),
        email=faker.email(),
        degree=random.choice(list(DegreeEnum)),
        phone=faker.numerify("+7##########"),
        group_id=create_group.id)
    student = university_service.create_student_user(student_request=student_request)

    yield student

    Logger.info("Cleanup student")
    university_service.delete_student_user(student_id=student.id)


@pytest.fixture(scope="function", autouse=False)
def university_service(authorized_university_api_utils):
    return UniversityService(api_utils=authorized_university_api_utils)


@pytest.fixture(scope="function", autouse=False)
def create_teacher(university_service):
    Logger.info("Create teacher")
    teacher_request = TeacherRequest(
        first_name=faker.first_name(),
        last_name=faker.last_name(),
        subject=random.choice(list(SubjectEnum)))
    teacher = university_service.create_teacher_user(teacher_request=teacher_request)

    yield teacher

    Logger.info("Cleanup teacher")
    university_service.delete_teacher(teacher_id=teacher.id)


@pytest.fixture(scope="function", autouse=False)
def create_grade(university_service, create_student, create_teacher):
    Logger.info("Create grade")
    grade_request = GradeRequest(
        student_id=create_student.id,
        teacher_id=create_teacher.id,
        grade=generate_grade_values()[0])

    grade = university_service.create_grade(grade_request=grade_request)

    yield grade

    Logger.info("Cleanup grade")
    university_service.delete_grade(grade_id=grade.id)


@pytest.fixture(scope="function", autouse=False)
def grade_factory(university_service, create_student, create_teacher):
    created_grades = []

    def create_grade(grade_value: int):
        grade_request = GradeRequest(
            student_id=create_student.id,
            teacher_id=create_teacher.id,
            grade=grade_value)

        created_grade = university_service.create_grade(grade_request=grade_request)

        created_grades.append(created_grade)

        return created_grade

    yield create_grade

    Logger.info("Cleanup grades")
    for grade_to_delete in reversed(created_grades):
        university_service.delete_grade(grade_id=grade_to_delete.id)


@pytest.fixture
def clean_university():
    yield

    clear_university_db()


def wait_for_service(url: str, timeout: int = 180):
    start_time = time.time()

    while time.time() < start_time + timeout:
        try:
            response = requests.get(url + "/docs", timeout=5)
            response.raise_for_status()
            return
        except requests.RequestException:
            time.sleep(1)

    raise RuntimeError(
        f"Service {url} wasn't started during {timeout} seconds."
    )


@pytest.fixture(scope="session", autouse=True)
def services_readiness():
    wait_for_service(AuthService.SERVICE_URL)
    wait_for_service(UniversityService.SERVICE_URL)
