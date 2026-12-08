from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SavingsPlansPurchaseRecommendationMetadata(SdkBaseModel):
    recommendation_id: Optional[str] = Field(default=UNSET, alias="RecommendationId")
    """The unique identifier for the recommendation set."""

    generation_timestamp: Optional[str] = Field(default=UNSET, alias="GenerationTimestamp")
    """The timestamp that shows when the recommendations were generated."""

    additional_metadata: Optional[str] = Field(default=UNSET, alias="AdditionalMetadata")
    """Additional metadata that might be applicable to the recommendation."""


class SavingsPlansPurchaseRecommendationMetadataDict(TypedDict):
    recommendation_id: NotRequired[str]
    generation_timestamp: NotRequired[str]
    additional_metadata: NotRequired[str]
