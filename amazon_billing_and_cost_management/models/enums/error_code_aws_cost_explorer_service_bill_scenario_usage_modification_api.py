from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCodeAwsCostExplorerServiceBillScenarioUsageModificationApi(str, Enum):
    """The error code associated with the failed operation."""

    BAD_REQUEST = "BAD_REQUEST"
    NOT_FOUND = "NOT_FOUND"
    CONFLICT = "CONFLICT"
    INTERNAL_SERVER_ERROR = "INTERNAL_SERVER_ERROR"

    __str__ = str.__str__


ErrorCodeAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr: TypeAlias = Annotated[
    ErrorCodeAwsCostExplorerServiceBillScenarioUsageModificationApi | str,
    open_enum_validator(ErrorCodeAwsCostExplorerServiceBillScenarioUsageModificationApi),
]
