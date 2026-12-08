from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReasonAwsCostExplorerServiceExportApi(str, Enum):
    """The description for the status code."""

    INSUFFICIENT_PERMISSION = "INSUFFICIENT_PERMISSION"
    BILL_OWNER_CHANGED = "BILL_OWNER_CHANGED"
    INTERNAL_FAILURE = "INTERNAL_FAILURE"
    DEPRECATED = "DEPRECATED"

    __str__ = str.__str__


StatusReasonAwsCostExplorerServiceExportApiOrStr: TypeAlias = Annotated[
    StatusReasonAwsCostExplorerServiceExportApi | str, open_enum_validator(StatusReasonAwsCostExplorerServiceExportApi)
]
