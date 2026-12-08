from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_date_time_value import TypeDateTimeValueOrStr


class DateTimeValue(SdkBaseModel):
    type_: TypeDateTimeValueOrStr = Field(alias="type")
    """The type of date/time value: ABSOLUTE for specific dates or RELATIVE for dynamic time periods."""

    value: str
    """The actual date/time value."""


class DateTimeValueDict(TypedDict):
    type_: TypeDateTimeValueOrStr
    value: str
