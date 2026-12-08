from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_time_range import DateTimeRange, DateTimeRangeDict
from .schedule_config import ScheduleConfig, ScheduleConfigDict


class UpdateScheduledReportRequest(SdkBaseModel):
    arn: str
    """The ARN of the scheduled report to update."""

    name: Optional[str] = UNSET
    """The new name for the scheduled report."""

    description: Optional[str] = UNSET
    """The new description for the scheduled report."""

    dashboard_arn: Optional[str] = Field(default=UNSET, alias="dashboardArn")
    """The ARN of the dashboard to associate with the scheduled report."""

    scheduled_report_execution_role_arn: Optional[str] = Field(default=UNSET, alias="scheduledReportExecutionRoleArn")
    """The ARN of the IAM role that the scheduled report uses to execute. Amazon Web Services Billing and Cost
    Management Dashboards will assume this IAM role while executing the scheduled report."""

    schedule_config: Optional[ScheduleConfig] = Field(default=UNSET, alias="scheduleConfig")
    widget_ids: Optional[list[str]] = Field(default=UNSET, alias="widgetIds")
    """The list of widget identifiers to include in the scheduled report. If not specified, all widgets in the dashboard
    are included."""

    widget_date_range_override: Optional[DateTimeRange] = Field(default=UNSET, alias="widgetDateRangeOverride")
    clear_widget_ids: Optional[bool] = Field(default=UNSET, alias="clearWidgetIds")
    """Set to true to clear existing widgetIds."""

    clear_widget_date_range_override: Optional[bool] = Field(default=UNSET, alias="clearWidgetDateRangeOverride")
    """Set to true to clear existing widgetDateRangeOverride."""


class UpdateScheduledReportRequestDict(TypedDict):
    arn: str
    name: NotRequired[str]
    description: NotRequired[str]
    dashboard_arn: NotRequired[str]
    scheduled_report_execution_role_arn: NotRequired[str]
    schedule_config: NotRequired[ScheduleConfigDict]
    widget_ids: NotRequired[list[str]]
    widget_date_range_override: NotRequired[DateTimeRangeDict]
    clear_widget_ids: NotRequired[bool]
    clear_widget_date_range_override: NotRequired[bool]
