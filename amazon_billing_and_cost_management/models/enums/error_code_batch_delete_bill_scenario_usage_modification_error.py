from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCodeBatchDeleteBillScenarioUsageModificationError(str, Enum):
    """The code associated with the error."""

    BAD_REQUEST = "BAD_REQUEST"
    CONFLICT = "CONFLICT"
    INTERNAL_SERVER_ERROR = "INTERNAL_SERVER_ERROR"

    __str__ = str.__str__


ErrorCodeBatchDeleteBillScenarioUsageModificationErrorOrStr: TypeAlias = Annotated[
    ErrorCodeBatchDeleteBillScenarioUsageModificationError | str,
    open_enum_validator(ErrorCodeBatchDeleteBillScenarioUsageModificationError),
]
