from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActiveTimeRange(SdkBaseModel):
    active_after_inclusive: str = Field(alias="activeAfterInclusive")
    """The inclusive time range start date."""

    active_before_inclusive: str = Field(alias="activeBeforeInclusive")
    """The inclusive time range end date."""


class ActiveTimeRangeDict(TypedDict):
    active_after_inclusive: str
    active_before_inclusive: str
