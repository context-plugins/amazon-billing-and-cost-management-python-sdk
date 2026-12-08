from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_code_aws_cost_explorer_service_scheduled_report_api import (
    StatusCodeAwsCostExplorerServiceScheduledReportApiOrStr,
)
from .enums.status_reason_aws_cost_explorer_service_scheduled_report_api import (
    StatusReasonAwsCostExplorerServiceScheduledReportApiOrStr,
)


class BcmDashboardsHealthStatus(SdkBaseModel):
    status_code: StatusCodeAwsCostExplorerServiceScheduledReportApiOrStr = Field(alias="statusCode")
    """The health status code. HEALTHY indicates the scheduled report is configured properly and has all required
    permissions to execute. UNHEALTHY indicates the scheduled report is unable to deliver the notification to the
    default Amazon EventBridge EventBus in your account and your action is needed. The reason for the unhealthy state is
    captured in the health status reasons."""

    last_refreshed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRefreshedAt")
    """The timestamp when the health status was last refreshed."""

    status_reasons: Optional[list[StatusReasonAwsCostExplorerServiceScheduledReportApiOrStr]] = Field(
        default=UNSET, alias="statusReasons"
    )
    """The list of reasons for the current health status. Only present when the status is UNHEALTHY."""


class BcmDashboardsHealthStatusDict(TypedDict):
    status_code: StatusCodeAwsCostExplorerServiceScheduledReportApiOrStr
    last_refreshed_at: NotRequired[RFC3339DateTime]
    status_reasons: NotRequired[list[StatusReasonAwsCostExplorerServiceScheduledReportApiOrStr]]
