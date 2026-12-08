from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict


class GetApproximateUsageRecordsResponse(SdkBaseModel):
    services: Optional[dict[str, int]] = Field(default=UNSET, alias="Services")
    """The service metadata for the service or services in the response."""

    total_records: Optional[int] = Field(default=UNSET, alias="TotalRecords")
    """The total number of usage records for all services in the services list."""

    lookback_period: Optional[DateInterval] = Field(default=UNSET, alias="LookbackPeriod")


class GetApproximateUsageRecordsResponseDict(TypedDict):
    services: NotRequired[dict[str, int]]
    total_records: NotRequired[int]
    lookback_period: NotRequired[DateIntervalDict]
