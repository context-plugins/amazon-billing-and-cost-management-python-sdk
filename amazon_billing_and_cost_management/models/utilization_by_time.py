from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .reservation_aggregates import ReservationAggregates, ReservationAggregatesDict
from .reservation_utilization_group import ReservationUtilizationGroup, ReservationUtilizationGroupDict


class UtilizationByTime(SdkBaseModel):
    time_period: Optional[DateInterval] = Field(default=UNSET, alias="TimePeriod")
    groups: Optional[list[ReservationUtilizationGroup]] = Field(default=UNSET, alias="Groups")
    """The groups that this utilization result uses."""

    total: Optional[ReservationAggregates] = Field(default=UNSET, alias="Total")


class UtilizationByTimeDict(TypedDict):
    time_period: NotRequired[DateIntervalDict]
    groups: NotRequired[list[ReservationUtilizationGroupDict]]
    total: NotRequired[ReservationAggregatesDict]
