from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Interval(SdkBaseModel):
    start_date_inclusive: str = Field(alias="startDateInclusive")
    """The start date of the interval. This date is included in the interval."""

    end_date_inclusive: str = Field(alias="endDateInclusive")
    """The end date of the interval. This date is included in the interval."""


class IntervalDict(TypedDict):
    start_date_inclusive: str
    end_date_inclusive: str
