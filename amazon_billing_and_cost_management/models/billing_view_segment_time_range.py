from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BillingViewSegmentTimeRange(SdkBaseModel):
    begin_date_inclusive: Optional[str] = Field(default=UNSET, alias="beginDateInclusive")
    """The inclusive start of the time range. This value can't be in the future."""

    end_date_exclusive: Optional[str] = Field(default=UNSET, alias="endDateExclusive")
    """The exclusive end of the time range. This value must be after beginDateInclusive."""


class BillingViewSegmentTimeRangeDict(TypedDict):
    begin_date_inclusive: NotRequired[str]
    end_date_exclusive: NotRequired[str]
