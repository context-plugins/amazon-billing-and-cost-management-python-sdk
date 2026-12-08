from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .group import Group, GroupDict
from .metric_value import MetricValue, MetricValueDict


class ResultByTime(SdkBaseModel):
    time_period: Optional[DateInterval] = Field(default=UNSET, alias="TimePeriod")
    total: Optional[dict[str, MetricValue]] = Field(default=UNSET, alias="Total")
    """The total amount of cost or usage accrued during the time period."""

    groups: Optional[list[Group]] = Field(default=UNSET, alias="Groups")
    """The groups that this time period includes."""

    estimated: Optional[bool] = Field(default=UNSET, alias="Estimated")
    """Determines whether the result is estimated."""


class ResultByTimeDict(TypedDict):
    time_period: NotRequired[DateIntervalDict]
    total: NotRequired[dict[str, MetricValueDict]]
    groups: NotRequired[list[GroupDict]]
    estimated: NotRequired[bool]
