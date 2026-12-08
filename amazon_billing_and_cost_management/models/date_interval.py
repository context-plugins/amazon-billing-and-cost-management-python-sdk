from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DateInterval(SdkBaseModel):
    start: str = Field(alias="Start")
    """The beginning of the time period. The start date is inclusive. For example, if start is 2017-01-01, Amazon Web
    Services retrieves cost and usage data starting at 2017-01-01 up to the end date. The start date must be equal to or
    no later than the current date to avoid a validation error."""

    end: str = Field(alias="End")
    """The end of the time period. The end date is exclusive. For example, if end is 2017-05-01, Amazon Web Services
    retrieves cost and usage data from the start date up to, but not including, 2017-05-01."""


class DateIntervalDict(TypedDict):
    start: str
    end: str
