from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.lookback_period_in_days_rightsizing_recommendation_metadata import (
    LookbackPeriodInDaysRightsizingRecommendationMetadataOrStr,
)


class RightsizingRecommendationMetadata(SdkBaseModel):
    recommendation_id: Optional[str] = Field(default=UNSET, alias="RecommendationId")
    """The ID for the recommendation."""

    generation_timestamp: Optional[str] = Field(default=UNSET, alias="GenerationTimestamp")
    """The timestamp for when Amazon Web Services made the recommendation."""

    lookback_period_in_days: Optional[LookbackPeriodInDaysRightsizingRecommendationMetadataOrStr] = Field(
        default=UNSET, alias="LookbackPeriodInDays"
    )
    """The number of days of previous usage that Amazon Web Services considers when making the recommendation."""

    additional_metadata: Optional[str] = Field(default=UNSET, alias="AdditionalMetadata")
    """Additional metadata that might be applicable to the recommendation."""


class RightsizingRecommendationMetadataDict(TypedDict):
    recommendation_id: NotRequired[str]
    generation_timestamp: NotRequired[str]
    lookback_period_in_days: NotRequired[LookbackPeriodInDaysRightsizingRecommendationMetadataOrStr]
    additional_metadata: NotRequired[str]
