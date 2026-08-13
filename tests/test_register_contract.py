import pytest
import requests.status_codes
from faker import Faker

from services.auth.helpers.auth_helper import AuthHelper
from utils.password_generator import generate_password

faker = Faker()


class TestRegisterContract:
    def test_register_valid_user(self, auth_api_utils_anonym):
        auth_helper = AuthHelper(api_utils=auth_api_utils_anonym)

        password = generate_password(
            length=12,
            use_digits=True,
            use_special=True
        )

        user = {
            "username": faker.user_name(),
            "password": password,
            "password_repeat": password,
            "email": faker.email()
        }

        response = auth_helper.post_register(data=user)

        assert response.status_code == requests.status_codes.codes.created, \
            (f"Wrong status code, Actual: '{response.status_code}', "
             f"Expected: '{requests.status_codes.codes.created}'")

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

        password = generate_password(
            length=password_length,
            use_digits=True,
            use_special=True
        )

        user = {
            "username": faker.user_name(),
            "password": password,
            "password_repeat": password,
            "email": faker.email()
        }

        response = auth_helper.post_register(data=user)

        assert response.status_code == expected_status, \
            (f"Wrong status code, Actual: '{response.status_code}', "
             f"Expected: '{expected_status}'")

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

        password = generate_password(
            length=12,
            use_digits=use_digits,
            use_special=use_special
        )

        user = {
            "username": faker.user_name(),
            "password": password,
            "password_repeat": password,
            "email": faker.email()
        }

        response = auth_helper.post_register(data=user)

        assert response.status_code == expected_status, \
            (f"Wrong status code, Actual: '{response.status_code}', "
             f"Expected: '{expected_status}'")

    def test_register_duplicate_email(self, auth_api_utils_anonym):
        auth_helper = AuthHelper(api_utils=auth_api_utils_anonym)
        email = faker.email()
        first_password = generate_password()
        second_password = generate_password()

        first_user = {
            "username": faker.user_name(),
            "password": first_password,
            "password_repeat": first_password,
            "email": email
        }

        second_user = {
            "username": faker.user_name(),
            "password": second_password,
            "password_repeat": second_password,
            "email": email
        }

        first_response = auth_helper.post_register(data=first_user)
        second_response = auth_helper.post_register(data=second_user)

        assert first_response.status_code == requests.status_codes.codes.created, \
            (f"Wrong status code, Actual: '{first_response.status_code}', "
             f"Expected: '{requests.status_codes.codes.created}'")


        assert second_response.status_code == requests.status_codes.codes.conflict, \
            (f"Wrong status code, Actual: '{second_response.status_code}', "
             f"Expected: '{requests.status_codes.codes.conflict}'")


