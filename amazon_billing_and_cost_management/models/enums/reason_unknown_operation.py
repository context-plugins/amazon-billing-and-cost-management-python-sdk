from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonUnknownOperation(str, Enum):
    """The reason for the validation exception."""

    UNKNOWN_OPERATION = "unknownOperation"
    CANNOT_PARSE = "cannotParse"
    FIELD_VALIDATION_FAILED = "fieldValidationFailed"
    OTHER = "other"

    __str__ = str.__str__


ReasonUnknownOperationOrStr: TypeAlias = Annotated[
    ReasonUnknownOperation | str, open_enum_validator(ReasonUnknownOperation)
]
