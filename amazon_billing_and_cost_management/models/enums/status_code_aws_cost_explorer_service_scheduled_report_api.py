from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCodeAwsCostExplorerServiceScheduledReportApi(str, Enum):
    """The health status code. HEALTHY indicates the scheduled report is configured properly and has all required
    permissions to execute. UNHEALTHY indicates the scheduled report is unable to deliver the notification to the
    default Amazon EventBridge EventBus in your account and your action is needed. The reason for the unhealthy state is
    captured in the health status reasons."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"

    __str__ = str.__str__


StatusCodeAwsCostExplorerServiceScheduledReportApiOrStr: TypeAlias = Annotated[
    StatusCodeAwsCostExplorerServiceScheduledReportApi | str,
    open_enum_validator(StatusCodeAwsCostExplorerServiceScheduledReportApi),
]
