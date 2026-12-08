from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.generation_status import GenerationStatusOrStr


class GenerationSummary(SdkBaseModel):
    recommendation_id: Optional[str] = Field(default=UNSET, alias="RecommendationId")
    """Indicates the ID for this specific recommendation."""

    generation_status: Optional[GenerationStatusOrStr] = Field(default=UNSET, alias="GenerationStatus")
    """Indicates whether the recommendation generation succeeded, is processing, or failed."""

    generation_started_time: Optional[str] = Field(default=UNSET, alias="GenerationStartedTime")
    """Indicates the start time of the recommendation generation."""

    generation_completion_time: Optional[str] = Field(default=UNSET, alias="GenerationCompletionTime")
    """Indicates the completion time of the recommendation generation."""

    estimated_completion_time: Optional[str] = Field(default=UNSET, alias="EstimatedCompletionTime")
    """Indicates the estimated time for when the recommendation generation will complete."""


class GenerationSummaryDict(TypedDict):
    recommendation_id: NotRequired[str]
    generation_status: NotRequired[GenerationStatusOrStr]
    generation_started_time: NotRequired[str]
    generation_completion_time: NotRequired[str]
    estimated_completion_time: NotRequired[str]
