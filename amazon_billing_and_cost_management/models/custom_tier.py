from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomTier(SdkBaseModel):
    begin_range_inclusive: float = Field(alias="BeginRangeInclusive")
    """The inclusive start of the usage range that this tier applies to."""

    end_range_exclusive: Optional[float] = Field(default=UNSET, alias="EndRangeExclusive")
    """The exclusive end of the usage range that this tier applies to. If you don't specify a value, this tier applies
    to all usage that is greater than or equal to BeginRangeInclusive."""

    rate_value: float = Field(alias="RateValue")
    """The rate that's applied to the usage that falls within this tier."""


class CustomTierDict(TypedDict):
    begin_range_inclusive: float
    end_range_exclusive: NotRequired[float]
    rate_value: float
