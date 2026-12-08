from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartSavingsPlansPurchaseRecommendationGenerationResponse(SdkBaseModel):
    recommendation_id: Optional[str] = Field(default=UNSET, alias="RecommendationId")
    """The ID for this specific recommendation."""

    generation_started_time: Optional[str] = Field(default=UNSET, alias="GenerationStartedTime")
    """The start time of the recommendation generation."""

    estimated_completion_time: Optional[str] = Field(default=UNSET, alias="EstimatedCompletionTime")
    """The estimated time for when the recommendation generation will complete."""


class StartSavingsPlansPurchaseRecommendationGenerationResponseDict(TypedDict):
    recommendation_id: NotRequired[str]
    generation_started_time: NotRequired[str]
    estimated_completion_time: NotRequired[str]
