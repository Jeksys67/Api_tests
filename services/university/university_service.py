from services.general.base_service import BaseService
from services.general.models.success_response import SuccessResponse
from services.university.helpers.grade_helper import GradeHelper
from services.university.helpers.group_helper import GroupHelper
from services.university.helpers.student_helper import StudentHelper
from services.university.helpers.teacher_helper import TeacherHelper
from services.university.models.grade_request import GradeRequest
from services.university.models.grade_response import GradeResponse
from services.university.models.grade_statistics_response import GradeStatisticResponse
from services.university.models.group_request import GroupRequest
from services.university.models.group_response import GroupResponse
from services.university.models.student_request import StudentRequest
from services.university.models.student_response import StudentResponse
from services.university.models.teacher_request import TeacherRequest
from services.university.models.teacher_response import TeacherResponse
from utils.api_utils import ApiUtils


class UniversityService(BaseService):
    SERVICE_URL = "http://localhost:8001"

    def __init__(self, api_utils: ApiUtils):
        super().__init__(api_utils)

        self.group_helper = GroupHelper(self.api_utils)
        self.student_helper = StudentHelper(self.api_utils)
        self.teacher_helper = TeacherHelper(self.api_utils)
        self.grade_helper = GradeHelper(self.api_utils)

    def create_group(self, group_request: GroupRequest) -> GroupResponse:
        response = self.group_helper.post_group(json=group_request.model_dump())
        return GroupResponse(**response.json())

    def create_student_user(self, student_request: StudentRequest) -> StudentResponse:
        response = self.student_helper.post_student(json=student_request.model_dump())
        return StudentResponse(**response.json())

    def create_teacher_user(self, teacher_request: TeacherRequest) -> TeacherResponse:
        response = self.teacher_helper.post_teacher(json=teacher_request.model_dump())
        return TeacherResponse(**response.json())

    def create_grade(self, grade_request: GradeRequest) -> GradeResponse:
        response = self.grade_helper.post_grade(data=grade_request.model_dump())
        return GradeResponse(**response.json())

    def update_name_group(self, group_id: int, group_request: GroupRequest) -> GroupResponse:
        response = self.group_helper.put_group(group_id=group_id, json=group_request.model_dump(), )
        return GroupResponse(**response.json())

    def delete_student_user(self, student_id: int) -> SuccessResponse:
        response = self.student_helper.delete_student(student_id=student_id)
        return SuccessResponse(**response.json())

    def get_grade_statistics(
            self,
            student_id: int | None = None,
            teacher_id: int | None = None,
            group_id: int | None = None) -> GradeStatisticResponse:
        response = self.grade_helper.get_grade_stats(
            student_id=student_id,
            teacher_id=teacher_id,
            group_id=group_id)

        return GradeStatisticResponse(**response.json())

    def get_teacher_info(self, teacher_id: int) -> TeacherResponse:
        response = self.teacher_helper.get_teacher(teacher_id=teacher_id)
        return TeacherResponse(**response.json())

    def delete_grade(self, grade_id: int) -> SuccessResponse:
        response = self.grade_helper.delete_grade(grade_id=grade_id)
        return SuccessResponse(**response.json())

    def delete_teacher(self, teacher_id: int) -> SuccessResponse:
        response = self.teacher_helper.delete_teacher(teacher_id=teacher_id)
        return SuccessResponse(**response.json())

    def delete_group(self, group_id: int) -> SuccessResponse:
        response = self.group_helper.delete_group(group_id=group_id)
        return SuccessResponse(**response.json())
