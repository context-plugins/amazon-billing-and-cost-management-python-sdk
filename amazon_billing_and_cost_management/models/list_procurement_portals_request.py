from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListProcurementPortalsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. You received this token from a previous call."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another call
    with the returned NextToken value. Default is 100."""


class ListProcurementPortalsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
