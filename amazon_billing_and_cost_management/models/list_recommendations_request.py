from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict
from .order_by import OrderBy, OrderByDict


class ListRecommendationsRequest(SdkBaseModel):
    filter: Optional[Filter] = UNSET
    order_by: Optional[OrderBy] = Field(default=UNSET, alias="orderBy")
    include_all_recommendations: Optional[str] = Field(default=UNSET, alias="includeAllRecommendations")
    """List of all recommendations for a resource, or a single recommendation if de-duped by resourceId."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of recommendations that are returned for the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results."""


class ListRecommendationsRequestDict(TypedDict):
    filter: NotRequired[FilterDict]
    order_by: NotRequired[OrderByDict]
    include_all_recommendations: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
