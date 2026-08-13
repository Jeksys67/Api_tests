import requests.status_codes

from services.university.helpers.student_helper import StudentHelper


class TestStudentDeleteContract:
    def test_student_delete(self, authorized_university_api_utils, create_student):
        student_helper = StudentHelper(api_utils=authorized_university_api_utils)
        student_id = create_student.id
        response = student_helper.delete_student(student_id=student_id)

        assert response.status_code == requests.status_codes.codes.ok, \
            (f"Wrong status code, Actual: '{response.status_code}', "
             f"Expected: '{requests.status_codes.codes.ok}'")
