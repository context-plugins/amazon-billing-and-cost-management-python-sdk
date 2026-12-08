from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .request_filter import RequestFilter, RequestFilterDict


class ListRecommendedActionsRequest(SdkBaseModel):
    filter: Optional[RequestFilter] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that indicates the next set of results that you want to retrieve."""


class ListRecommendedActionsRequestDict(TypedDict):
    filter: NotRequired[RequestFilterDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
