from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_time_range import DateTimeRange, DateTimeRangeDict
from .schedule_config import ScheduleConfig, ScheduleConfigDict


class ScheduledReportInput(SdkBaseModel):
    name: str
    """The name of the scheduled report."""

    dashboard_arn: str = Field(alias="dashboardArn")
    """The ARN of the dashboard to generate the scheduled report from."""

    scheduled_report_execution_role_arn: str = Field(alias="scheduledReportExecutionRoleArn")
    """The ARN of the IAM role that the scheduled report uses to execute. Amazon Web Services Billing and Cost
    Management Dashboards will assume this IAM role while executing the scheduled report."""

    schedule_config: ScheduleConfig = Field(alias="scheduleConfig")
    description: Optional[str] = UNSET
    """A description of the scheduled report's purpose or contents."""

    widget_ids: Optional[list[str]] = Field(default=UNSET, alias="widgetIds")
    """The list of widget identifiers to include in the scheduled report. If not specified, all widgets in the dashboard
    are included."""

    widget_date_range_override: Optional[DateTimeRange] = Field(default=UNSET, alias="widgetDateRangeOverride")


class ScheduledReportInputDict(TypedDict):
    name: str
    dashboard_arn: str
    scheduled_report_execution_role_arn: str
    schedule_config: ScheduleConfigDict
    description: NotRequired[str]
    widget_ids: NotRequired[list[str]]
    widget_date_range_override: NotRequired[DateTimeRangeDict]
