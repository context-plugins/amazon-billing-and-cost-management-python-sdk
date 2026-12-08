from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonCannotParse(str, Enum):
    """Provides a single, overarching explanation for the validation failure."""

    UNKNOWN_OPERATION = "unknownOperation"
    CANNOT_PARSE = "cannotParse"
    FIELD_VALIDATION_FAILED = "fieldValidationFailed"
    OTHER = "other"

    __str__ = str.__str__


ReasonCannotParseOrStr: TypeAlias = Annotated[ReasonCannotParse | str, open_enum_validator(ReasonCannotParse)]
