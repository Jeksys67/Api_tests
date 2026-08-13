from faker import Faker

from services.university.models.group_request import GroupRequest

faker = Faker()


class TestUpdateGroup:
    def test_update_group_authorized(self, university_service, create_group):
        new_group_name = faker.name()
        group_request = GroupRequest(name=new_group_name)
        updated_group = university_service.update_name_group(
            group_id=create_group.id,
            group_request=group_request
        )

        assert updated_group.name == new_group_name, \
            (f"Wrong group name, Actual: '{updated_group.name}', "
             f"Expected: '{new_group_name}'")
