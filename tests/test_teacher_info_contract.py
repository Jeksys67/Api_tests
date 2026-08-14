import requests.status_codes

from services.university.helpers.teacher_helper import TeacherHelper


class TestTeacherContract:
    def test_teacher_get_info(self, authorized_university_api_utils, create_teacher):
        teacher_helper = TeacherHelper(api_utils=authorized_university_api_utils)
        response = teacher_helper.get_teacher(teacher_id=create_teacher.id)

        assert response.status_code == requests.status_codes.codes.ok, \
            (f"Wrong status code, Actual: '{response.status_code}', "
             f"Expected: '{requests.status_codes.codes.ok}'")
