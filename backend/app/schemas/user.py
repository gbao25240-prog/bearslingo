from datetime import datetime
from typing import Annotated

from pydantic import AfterValidator, BaseModel, ConfigDict, EmailStr, Field, HttpUrl, StringConstraints

Email = Annotated[EmailStr, AfterValidator(str.lower)]
Password = Annotated[str, Field(min_length=8, max_length=128)]
Name = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=50)]


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Register(Strict):
    email: Email
    password: Password
    display_name: Name


class Login(Strict):
    email: Email
    password: str = Field(max_length=128)


class EmailOnly(Strict):
    email: Email


class Token(Strict):
    token: str = Field(max_length=100)


class VerifyEmail(Token):
    password: str = Field(max_length=128)


class Reset(Token):
    password: Password


class Profile(Strict):
    display_name: Name
    avatar_url: HttpUrl | None = None


class ChangePassword(Strict):
    current_password: str = Field(max_length=128)
    new_password: Password


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    email: str
    display_name: str
    avatar_url: str | None
    email_verified: bool
    role: str = "user"
    is_active: bool = True
    created_at: datetime
