import random
from services.university.models.base_grade import MIN_GRADE, MAX_GRADE


def generate_grade() -> int:
    return random.randint(MIN_GRADE, MAX_GRADE)


def generate_grades(count: int = 2) -> list[int]:
    return random.sample(range(MIN_GRADE, MAX_GRADE + 1), k=count)
