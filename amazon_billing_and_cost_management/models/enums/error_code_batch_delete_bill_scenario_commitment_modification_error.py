from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCodeBatchDeleteBillScenarioCommitmentModificationError(str, Enum):
    """The code associated with the error."""

    BAD_REQUEST = "BAD_REQUEST"
    CONFLICT = "CONFLICT"
    INTERNAL_SERVER_ERROR = "INTERNAL_SERVER_ERROR"

    __str__ = str.__str__


ErrorCodeBatchDeleteBillScenarioCommitmentModificationErrorOrStr: TypeAlias = Annotated[
    ErrorCodeBatchDeleteBillScenarioCommitmentModificationError | str,
    open_enum_validator(ErrorCodeBatchDeleteBillScenarioCommitmentModificationError),
]
