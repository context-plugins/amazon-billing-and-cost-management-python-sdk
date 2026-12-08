from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coverage import Coverage, CoverageDict
from .coverage_by_time import CoverageByTime, CoverageByTimeDict


class GetReservationCoverageResponse(SdkBaseModel):
    coverages_by_time: list[CoverageByTime] = Field(alias="CoveragesByTime")
    """The amount of time that your reservations covered."""

    total: Optional[Coverage] = Field(default=UNSET, alias="Total")
    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token for the next set of retrievable results. Amazon Web Services provides the token when the response from
    a previous call has more results than the maximum page size."""


class GetReservationCoverageResponseDict(TypedDict):
    coverages_by_time: list[CoverageByTimeDict]
    total: NotRequired[CoverageDict]
    next_page_token: NotRequired[str]
