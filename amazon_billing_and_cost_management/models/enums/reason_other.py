from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonOther(str, Enum):
    """The input fails to satisfy the constraints specified by an Amazon Web Services service."""

    UNKNOWN_OPERATION = "unknownOperation"
    CANNOT_PARSE = "cannotParse"
    FIELD_VALIDATION_FAILED = "fieldValidationFailed"
    OTHER = "other"

    __str__ = str.__str__


ReasonOtherOrStr: TypeAlias = Annotated[ReasonOther | str, open_enum_validator(ReasonOther)]
