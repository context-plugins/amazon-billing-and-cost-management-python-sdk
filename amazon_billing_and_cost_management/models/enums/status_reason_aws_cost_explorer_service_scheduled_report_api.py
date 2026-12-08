from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReasonAwsCostExplorerServiceScheduledReportApi(str, Enum):
    DATA_SOURCE_ACCESS_DENIED = "DATA_SOURCE_ACCESS_DENIED"
    EXECUTION_ROLE_ASSUME_FAILED = "EXECUTION_ROLE_ASSUME_FAILED"
    EXECUTION_ROLE_INSUFFICIENT_PERMISSIONS = "EXECUTION_ROLE_INSUFFICIENT_PERMISSIONS"
    DASHBOARD_NOT_FOUND = "DASHBOARD_NOT_FOUND"
    DASHBOARD_ACCESS_DENIED = "DASHBOARD_ACCESS_DENIED"
    INTERNAL_FAILURE = "INTERNAL_FAILURE"
    WIDGET_ID_NOT_FOUND = "WIDGET_ID_NOT_FOUND"

    __str__ = str.__str__


StatusReasonAwsCostExplorerServiceScheduledReportApiOrStr: TypeAlias = Annotated[
    StatusReasonAwsCostExplorerServiceScheduledReportApi | str,
    open_enum_validator(StatusReasonAwsCostExplorerServiceScheduledReportApi),
]
