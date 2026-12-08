from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonFieldValidationFailed(str, Enum):
    """The reason for the validation exception."""

    FIELD_VALIDATION_FAILED = "FieldValidationFailed"
    OTHER = "Other"

    __str__ = str.__str__


ReasonFieldValidationFailedOrStr: TypeAlias = Annotated[
    ReasonFieldValidationFailed | str, open_enum_validator(ReasonFieldValidationFailed)
]
