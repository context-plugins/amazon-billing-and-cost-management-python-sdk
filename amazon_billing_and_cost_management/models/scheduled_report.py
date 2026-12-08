from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .bcm_dashboards_health_status import BcmDashboardsHealthStatus, BcmDashboardsHealthStatusDict
from .date_time_range import DateTimeRange, DateTimeRangeDict
from .schedule_config import ScheduleConfig, ScheduleConfigDict


class ScheduledReport(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the scheduled report."""

    name: str
    """The name of the scheduled report."""

    dashboard_arn: str = Field(alias="dashboardArn")
    """The ARN of the dashboard associated with the scheduled report."""

    scheduled_report_execution_role_arn: str = Field(alias="scheduledReportExecutionRoleArn")
    """The ARN of the IAM role that the scheduled report uses to execute. Amazon Web Services Billing and Cost
    Management Dashboards will assume this IAM role while executing the scheduled report."""

    schedule_config: ScheduleConfig = Field(alias="scheduleConfig")
    description: Optional[str] = UNSET
    """A description of the scheduled report's purpose or contents."""

    widget_ids: Optional[list[str]] = Field(default=UNSET, alias="widgetIds")
    """The list of widget identifiers included in the scheduled report."""

    widget_date_range_override: Optional[DateTimeRange] = Field(default=UNSET, alias="widgetDateRangeOverride")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the scheduled report was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the scheduled report was last modified."""

    last_execution_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastExecutionAt")
    """The timestamp of the most recent execution of the scheduled report."""

    health_status: Optional[BcmDashboardsHealthStatus] = Field(default=UNSET, alias="healthStatus")


class ScheduledReportDict(TypedDict):
    arn: NotRequired[str]
    name: str
    dashboard_arn: str
    scheduled_report_execution_role_arn: str
    schedule_config: ScheduleConfigDict
    description: NotRequired[str]
    widget_ids: NotRequired[list[str]]
    widget_date_range_override: NotRequired[DateTimeRangeDict]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    last_execution_at: NotRequired[RFC3339DateTime]
    health_status: NotRequired[BcmDashboardsHealthStatusDict]
