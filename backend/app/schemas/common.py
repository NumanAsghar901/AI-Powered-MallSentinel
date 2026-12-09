import re
from typing import Annotated, Generic, TypeVar

from pydantic import AfterValidator, BaseModel, EmailStr, Field

T = TypeVar("T")


def _check_password(value: str) -> str:
    has_letter = False
    has_digit = False
    has_special = False
    for ch in value:
        if ch.isalpha():
            has_letter = True
        elif ch.isdigit():
            has_digit = True
        elif not ch.isspace():
            has_special = True
        if has_letter and has_digit and has_special:
            return value
    raise ValueError("Password must contain at least one letter, one number, and one special character")


Password = Annotated[str, Field(min_length=8, max_length=128), AfterValidator(_check_password)]
NormalizedEmail = Annotated[EmailStr, AfterValidator(lambda v: v.strip().lower())]
Name = Annotated[str, Field(min_length=2, max_length=150), AfterValidator(lambda v: v.strip())]
Phone = Annotated[str, Field(max_length=30, pattern=r"^[0-9+\-\s()]{7,30}$")]


class Page(BaseModel, Generic[T]):
    items: list[T]
    total: int
    page: int
    page_size: int


class Message(BaseModel):
    detail: str
