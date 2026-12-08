from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnterpriseSupportTimePeriod(SdkBaseModel):
    begin_date: str = Field(alias="beginDate")
    """The begin date of the time period."""

    end_date: Optional[str] = Field(default=UNSET, alias="endDate")
    """The end date of the time period."""


class EnterpriseSupportTimePeriodDict(TypedDict):
    begin_date: str
    end_date: NotRequired[str]
