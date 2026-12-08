from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reservation_aggregates import ReservationAggregates, ReservationAggregatesDict
from .utilization_by_time import UtilizationByTime, UtilizationByTimeDict


class GetReservationUtilizationResponse(SdkBaseModel):
    utilizations_by_time: list[UtilizationByTime] = Field(alias="UtilizationsByTime")
    """The amount of time that you used your Reserved Instances (RIs)."""

    total: Optional[ReservationAggregates] = Field(default=UNSET, alias="Total")
    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token for the next set of retrievable results. Amazon Web Services provides the token when the response from
    a previous call has more results than the maximum page size."""


class GetReservationUtilizationResponseDict(TypedDict):
    utilizations_by_time: list[UtilizationByTimeDict]
    total: NotRequired[ReservationAggregatesDict]
    next_page_token: NotRequired[str]
