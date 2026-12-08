from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReasonAwsCostExplorerServiceOperationsApi(str, Enum):
    """The reason for the failed status."""

    INSUFFICIENT_PERMISSION = "INSUFFICIENT_PERMISSION"
    BILL_OWNER_CHANGED = "BILL_OWNER_CHANGED"
    INTERNAL_FAILURE = "INTERNAL_FAILURE"
    DEPRECATED = "DEPRECATED"

    __str__ = str.__str__


StatusReasonAwsCostExplorerServiceOperationsApiOrStr: TypeAlias = Annotated[
    StatusReasonAwsCostExplorerServiceOperationsApi | str,
    open_enum_validator(StatusReasonAwsCostExplorerServiceOperationsApi),
]
