from pydantic import BaseModel, ConfigDict, EmailStr, field_validator, Field

SPECIAL_CHARS = '!#$%&()*+,-./:;<=>?@[]^_`{|}~'


class RegisterRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    username: str
    password: str = Field(min_length=8, max_length=99)
    password_repeat: str
    email: EmailStr


    @field_validator("password")
    def validate_password(cls, password: str) -> str:
        if not any(char.isdigit() for char in password):
            raise ValueError("Password must contains at least one digit")

        if not any(char in SPECIAL_CHARS for char in password):
            raise ValueError("Password must contains at least one special symbol;")

        return password