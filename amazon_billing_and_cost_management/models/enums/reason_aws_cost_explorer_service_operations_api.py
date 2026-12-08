from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonAwsCostExplorerServiceOperationsApi(str, Enum):
    """A static error code that's used to classify the type of failure."""

    INVALID_ARN = "INVALID_ARN"
    SERVICE_LIMIT_EXCEEDED = "SERVICE_LIMIT_EXCEEDED"
    ILLEGAL_CUSTOMLINEITEM = "ILLEGAL_CUSTOMLINEITEM"
    INTERNAL_SERVER_EXCEPTION = "INTERNAL_SERVER_EXCEPTION"
    INVALID_BILLING_PERIOD_RANGE = "INVALID_BILLING_PERIOD_RANGE"

    __str__ = str.__str__


ReasonAwsCostExplorerServiceOperationsApiOrStr: TypeAlias = Annotated[
    ReasonAwsCostExplorerServiceOperationsApi | str, open_enum_validator(ReasonAwsCostExplorerServiceOperationsApi)
]
