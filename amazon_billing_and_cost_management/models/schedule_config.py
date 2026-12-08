from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_aws_cost_explorer_service_scheduled_report_api import (
    StateAwsCostExplorerServiceScheduledReportApiOrStr,
)
from .schedule_period import SchedulePeriod, SchedulePeriodDict


class ScheduleConfig(SdkBaseModel):
    schedule_expression: Optional[str] = Field(default=UNSET, alias="scheduleExpression")
    """The schedule expression that specifies when to trigger the scheduled report run. This value must be a cron
    expression consisting of six fields separated by white spaces: cron(minutes hours day_of_month month day_of_week
    year)."""

    schedule_expression_time_zone: Optional[str] = Field(default=UNSET, alias="scheduleExpressionTimeZone")
    """The time zone for the schedule expression, for example, UTC."""

    schedule_period: Optional[SchedulePeriod] = Field(default=UNSET, alias="schedulePeriod")
    state: Optional[StateAwsCostExplorerServiceScheduledReportApiOrStr] = UNSET
    """The state of the schedule. ENABLED means the scheduled report runs according to its schedule expression. DISABLED
    means the scheduled report is paused and will not run until re-enabled."""


class ScheduleConfigDict(TypedDict):
    schedule_expression: NotRequired[str]
    schedule_expression_time_zone: NotRequired[str]
    schedule_period: NotRequired[SchedulePeriodDict]
    state: NotRequired[StateAwsCostExplorerServiceScheduledReportApiOrStr]
