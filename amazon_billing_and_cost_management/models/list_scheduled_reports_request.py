from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListScheduledReportsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next page of results. Use the value returned in the previous response."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call. Valid range is 1 to 100. The default value is 50."""


class ListScheduledReportsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
