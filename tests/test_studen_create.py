from faker import Faker

faker = Faker()


class TestStudent:
    def test_student_create_authorized(self, create_group, create_student):
        student_group_id = create_student.group_id
        group_id = create_group.id

        assert student_group_id == group_id, \
            (f"Wrong group id, Actual: '{student_group_id}', "
             f"Expected: '{group_id}'")
