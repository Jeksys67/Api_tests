import allure
import requests.status_codes
from faker import Faker

from services.university.helpers.group_helper import GroupHelper

faker = Faker()


@allure.epic("University")
@allure.feature("Group")
class TestGroupContract:
    @allure.story("Create group")
    @allure.title("Create group as anonym user")
    def test_create_group_anonym(self, university_api_utils_anonym):
        group_helper = GroupHelper(api_utils=university_api_utils_anonym)
        group_data = {"name": faker.name()}

        with allure.step("Create group as anonym user"):
            response = group_helper.post_group(group_data)

        with allure.step("Check response status code"):
            assert response.status_code == requests.status_codes.codes.unauthorized, \
                (f"Wrong status code, Actual: '{response.status_code}',"
                 f"Expected: '{requests.status_codes.codes.unauthorized}'")
