from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.recommendation_target import RecommendationTargetOrStr


class RightsizingRecommendationConfiguration(SdkBaseModel):
    recommendation_target: RecommendationTargetOrStr = Field(alias="RecommendationTarget")
    """The option to see recommendations within the same instance family or recommendations for instances across other
    families. The default value is SAME_INSTANCE_FAMILY."""

    benefits_considered: bool = Field(alias="BenefitsConsidered")
    """The option to consider RI or Savings Plans discount benefits in your savings calculation. The default value is
    TRUE."""


class RightsizingRecommendationConfigurationDict(TypedDict):
    recommendation_target: RecommendationTargetOrStr
    benefits_considered: bool
