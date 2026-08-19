import random
from services.university.models.base_grade import MIN_GRADE, MAX_GRADE


def generate_grade_values(count: int = 1) -> list[int]:
    return random.sample(
        range(MIN_GRADE, MAX_GRADE + 1),
        k=count)