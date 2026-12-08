from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .date_time_value import DateTimeValue, DateTimeValueDict


class DateTimeRange(SdkBaseModel):
    start_time: DateTimeValue = Field(alias="startTime")
    end_time: DateTimeValue = Field(alias="endTime")


class DateTimeRangeDict(TypedDict):
    start_time: DateTimeValueDict
    end_time: DateTimeValueDict
