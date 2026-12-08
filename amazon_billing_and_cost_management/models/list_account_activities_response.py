from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .activity_summary import ActivitySummary, ActivitySummaryDict


class ListAccountActivitiesResponse(SdkBaseModel):
    activities: list[ActivitySummary]
    """A brief information about the activities."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class ListAccountActivitiesResponseDict(TypedDict):
    activities: list[ActivitySummaryDict]
    next_token: NotRequired[str]
