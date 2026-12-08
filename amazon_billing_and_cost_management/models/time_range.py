from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TimeRange(SdkBaseModel):
    begin_date_inclusive: Optional[str] = Field(default=UNSET, alias="beginDateInclusive")
    """The inclusive start date of the time range."""

    end_date_inclusive: Optional[str] = Field(default=UNSET, alias="endDateInclusive")
    """The inclusive end date of the time range."""


class TimeRangeDict(TypedDict):
    begin_date_inclusive: NotRequired[str]
    end_date_inclusive: NotRequired[str]
