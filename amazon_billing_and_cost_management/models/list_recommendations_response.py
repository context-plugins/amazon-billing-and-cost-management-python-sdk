from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommendation import Recommendation, RecommendationDict


class ListRecommendationsResponse(SdkBaseModel):
    items: Optional[list[Recommendation]] = UNSET
    """List of all savings recommendations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results."""


class ListRecommendationsResponseDict(TypedDict):
    items: NotRequired[list[RecommendationDict]]
    next_token: NotRequired[str]
