from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonAwsCostExplorerServiceExportApi(str, Enum):
    """The reason for the validation exception."""

    UNKNOWN_OPERATION = "unknownOperation"
    CANNOT_PARSE = "cannotParse"
    FIELD_VALIDATION_FAILED = "fieldValidationFailed"
    OTHER = "other"

    __str__ = str.__str__


ReasonAwsCostExplorerServiceExportApiOrStr: TypeAlias = Annotated[
    ReasonAwsCostExplorerServiceExportApi | str, open_enum_validator(ReasonAwsCostExplorerServiceExportApi)
]
