from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SchedulePeriod(SdkBaseModel):
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The start time of the schedule period. If not specified, defaults to the time of the create or update request.
    The start time cannot be more than 5 minutes before the time of the request."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The end time of the schedule period. If not specified, defaults to 3 years from the time of the create or update
    request. The maximum allowed value is 3 years from the current time. Setting an end time beyond this limit returns a
    ValidationException."""


class SchedulePeriodDict(TypedDict):
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
