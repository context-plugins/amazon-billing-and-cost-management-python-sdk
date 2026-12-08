from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetRecommendationRequest(SdkBaseModel):
    recommendation_id: str = Field(alias="recommendationId")
    """The ID for the recommendation."""


class GetRecommendationRequestDict(TypedDict):
    recommendation_id: str
