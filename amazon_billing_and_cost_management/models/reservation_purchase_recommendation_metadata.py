from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReservationPurchaseRecommendationMetadata(SdkBaseModel):
    recommendation_id: Optional[str] = Field(default=UNSET, alias="RecommendationId")
    """The ID for the recommendation."""

    generation_timestamp: Optional[str] = Field(default=UNSET, alias="GenerationTimestamp")
    """The timestamp for when Amazon Web Services made the recommendation."""

    additional_metadata: Optional[str] = Field(default=UNSET, alias="AdditionalMetadata")
    """Additional metadata that might be applicable to the recommendation."""


class ReservationPurchaseRecommendationMetadataDict(TypedDict):
    recommendation_id: NotRequired[str]
    generation_timestamp: NotRequired[str]
    additional_metadata: NotRequired[str]
