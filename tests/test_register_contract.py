import allure
import pytest
import requests.status_codes
from faker import Faker

from services.auth.helpers.auth_helper import AuthHelper
from utils.password_generator import generate_password

faker = Faker()


@allure.epic("Auth")
@allure.feature("Registration")
class TestRegisterContract:
    @allure.story("Successful registration")
    @allure.title("Register valid user")
    def test_register_valid_user(self, auth_api_utils_anonym):
        auth_helper = AuthHelper(api_utils=auth_api_utils_anonym)

        with allure.step("Prepare valid user data"):
            password = generate_password(
                length=12,
                use_digits=True,
                use_special=True)

            user = {
                "username": faker.user_name(),
                "password": password,
                "password_repeat": password,
                "email": faker.email()}

        with allure.step("Register user"):
            response = auth_helper.post_register(data=user)

        with allure.step("Check response status code"):
            assert response.status_code == requests.status_codes.codes.created, \
                (f"Wrong status code, Actual: '{response.status_code}', "
                 f"Expected: '{requests.status_codes.codes.created}'")

    @allure.story("Password validation")
    @allure.title("Register user with password length {password_length}")
    @pytest.mark.parametrize(
        "password_length, expected_status",
        [
            (7, requests.status_codes.codes.unprocessable_entity),
            (8, requests.status_codes.codes.created),
            (99, requests.status_codes.codes.created),
            (100, requests.status_codes.codes.unprocessable_entity),
            (101, requests.status_codes.codes.unprocessable_entity),
        ]
    )
    def test_register_password_length(self, auth_api_utils_anonym, password_length, expected_status):
        auth_helper = AuthHelper(api_utils=auth_api_utils_anonym)

        with allure.step(f"Prepare user with password length {password_length}"):
            password = generate_password(
                length=password_length,
                use_digits=True,
                use_special=True)

            user = {
                "username": faker.user_name(),
                "password": password,
                "password_repeat": password,
                "email": faker.email()}

        with allure.step("Register user"):
            response = auth_helper.post_register(data=user)

        with allure.step("Check response status code"):
            assert response.status_code == expected_status, \
                (f"Wrong status code, Actual: '{response.status_code}', "
                 f"Expected: '{expected_status}'")

    @allure.story("Password validation")
    @allure.title("Register user with digits={use_digits}, special={use_special}")
    @pytest.mark.parametrize(
        "use_digits, use_special, expected_status",
        [
            (True, True, requests.status_codes.codes.created),
            (False, True, requests.status_codes.codes.unprocessable_entity),
            (True, False, requests.status_codes.codes.unprocessable_entity),
            (False, False, requests.status_codes.codes.unprocessable_entity),
        ]
    )
    def test_register_password_symbols(self, auth_api_utils_anonym, use_special, use_digits, expected_status):
        auth_helper = AuthHelper(api_utils=auth_api_utils_anonym)

        with allure.step("Prepare password with selected character types"):
            password = generate_password(
                length=12,
                use_digits=use_digits,
                use_special=use_special)

            user = {
                "username": faker.user_name(),
                "password": password,
                "password_repeat": password,
                "email": faker.email()}

        with allure.step("Register user"):
            response = auth_helper.post_register(data=user)

        with allure.step("Check response status code is"):
            assert response.status_code == expected_status, \
                (f"Wrong status code, Actual: '{response.status_code}', "
                 f"Expected: '{expected_status}'")

    @allure.story("Duplicate registration")
    @allure.title("Register two users with the same email")
    def test_register_duplicate_email(self, auth_api_utils_anonym):
        auth_helper = AuthHelper(api_utils=auth_api_utils_anonym)

        with allure.step("Prepare two users with the same email"):
            email = faker.email()

            first_password = generate_password()
            second_password = generate_password()

            first_user = {
                "username": faker.user_name(),
                "password": first_password,
                "password_repeat": first_password,
                "email": email}

            second_user = {
                "username": faker.user_name(),
                "password": second_password,
                "password_repeat": second_password,
                "email": email}

        with allure.step("Register first user"):
            auth_helper.post_register(data=first_user)

        with allure.step("Register second user with the same email"):
            second_response = auth_helper.post_register(data=second_user)

        with allure.step("Check duplicate email response status code"):
            assert second_response.status_code == requests.status_codes.codes.conflict, \
                (f"Wrong status code, Actual: '{second_response.status_code}', "
                 f"Expected: '{requests.status_codes.codes.conflict}'")
