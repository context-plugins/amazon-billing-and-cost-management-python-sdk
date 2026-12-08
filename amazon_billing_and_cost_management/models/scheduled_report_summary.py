from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bcm_dashboards_health_status import BcmDashboardsHealthStatus, BcmDashboardsHealthStatusDict
from .enums.state_scheduled_report_summary import StateScheduledReportSummaryOrStr


class ScheduledReportSummary(SdkBaseModel):
    arn: str
    """The ARN of the scheduled report."""

    name: str
    """The name of the scheduled report."""

    dashboard_arn: str = Field(alias="dashboardArn")
    """The ARN of the dashboard associated with the scheduled report."""

    schedule_expression: str = Field(alias="scheduleExpression")
    """The schedule expression that defines when the report runs."""

    state: StateScheduledReportSummaryOrStr
    """The state of the schedule: ENABLED or DISABLED."""

    health_status: BcmDashboardsHealthStatus = Field(alias="healthStatus")
    schedule_expression_time_zone: Optional[str] = Field(default=UNSET, alias="scheduleExpressionTimeZone")
    """The time zone for the schedule expression, for example, UTC."""

    widget_ids: Optional[list[str]] = Field(default=UNSET, alias="widgetIds")
    """The list of widget identifiers included in the scheduled report."""


class ScheduledReportSummaryDict(TypedDict):
    arn: str
    name: str
    dashboard_arn: str
    schedule_expression: str
    state: StateScheduledReportSummaryOrStr
    health_status: BcmDashboardsHealthStatusDict
    schedule_expression_time_zone: NotRequired[str]
    widget_ids: NotRequired[list[str]]
