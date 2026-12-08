from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCodeBatchUpdateBillScenarioCommitmentModificationError(str, Enum):
    """The code associated with the error."""

    BAD_REQUEST = "BAD_REQUEST"
    NOT_FOUND = "NOT_FOUND"
    CONFLICT = "CONFLICT"
    INTERNAL_SERVER_ERROR = "INTERNAL_SERVER_ERROR"

    __str__ = str.__str__


ErrorCodeBatchUpdateBillScenarioCommitmentModificationErrorOrStr: TypeAlias = Annotated[
    ErrorCodeBatchUpdateBillScenarioCommitmentModificationError | str,
    open_enum_validator(ErrorCodeBatchUpdateBillScenarioCommitmentModificationError),
]
