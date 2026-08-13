from pydantic import BaseModel, ConfigDict


class GradeStatisticsRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    student_id: int | None = None
    teacher_id: int | None = None
    group_id: int | None = None