from pydantic import BaseModel, ConfigDict, Field

from services.university.models.base_grade import MAX_GRADE, MIN_GRADE


class GradeStatisticResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    count: int = Field(ge=0)
    min: int | None = Field(ge=MIN_GRADE, le=MAX_GRADE)
    max: int | None = Field(ge=MIN_GRADE, le=MAX_GRADE)
    avg: float | None = Field(ge=MIN_GRADE, le=MAX_GRADE)
