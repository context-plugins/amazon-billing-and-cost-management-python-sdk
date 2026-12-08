from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommended_action import RecommendedAction, RecommendedActionDict


class ListRecommendedActionsResponse(SdkBaseModel):
    recommended_actions: list[RecommendedAction] = Field(alias="recommendedActions")
    """The list of recommended actions that satisfy the filter criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that indicates the next set of results that you want to retrieve."""


class ListRecommendedActionsResponseDict(TypedDict):
    recommended_actions: list[RecommendedActionDict]
    next_token: NotRequired[str]
