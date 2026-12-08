from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coverage import Coverage, CoverageDict
from .date_interval import DateInterval, DateIntervalDict
from .reservation_coverage_group import ReservationCoverageGroup, ReservationCoverageGroupDict


class CoverageByTime(SdkBaseModel):
    time_period: Optional[DateInterval] = Field(default=UNSET, alias="TimePeriod")
    groups: Optional[list[ReservationCoverageGroup]] = Field(default=UNSET, alias="Groups")
    """The groups of instances that the reservation covered."""

    total: Optional[Coverage] = Field(default=UNSET, alias="Total")


class CoverageByTimeDict(TypedDict):
    time_period: NotRequired[DateIntervalDict]
    groups: NotRequired[list[ReservationCoverageGroupDict]]
    total: NotRequired[CoverageDict]
