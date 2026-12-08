from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCodeAwsCostExplorerServiceOperationsApi(str, Enum):
    """The error code used for the analysis."""

    NO_USAGE_FOUND = "NO_USAGE_FOUND"
    INTERNAL_FAILURE = "INTERNAL_FAILURE"
    INVALID_SAVINGS_PLANS_TO_ADD = "INVALID_SAVINGS_PLANS_TO_ADD"
    INVALID_SAVINGS_PLANS_TO_EXCLUDE = "INVALID_SAVINGS_PLANS_TO_EXCLUDE"
    INVALID_ACCOUNT_ID = "INVALID_ACCOUNT_ID"

    __str__ = str.__str__


ErrorCodeAwsCostExplorerServiceOperationsApiOrStr: TypeAlias = Annotated[
    ErrorCodeAwsCostExplorerServiceOperationsApi | str,
    open_enum_validator(ErrorCodeAwsCostExplorerServiceOperationsApi),
]
