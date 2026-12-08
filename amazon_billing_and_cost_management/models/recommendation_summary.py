from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecommendationSummary(SdkBaseModel):
    group: Optional[str] = UNSET
    """The grouping of recommendations."""

    estimated_monthly_savings: Optional[float] = Field(default=UNSET, alias="estimatedMonthlySavings")
    """The estimated total savings resulting from modifications, on a monthly basis."""

    recommendation_count: Optional[int] = Field(default=UNSET, alias="recommendationCount")
    """The total number of instance recommendations."""


class RecommendationSummaryDict(TypedDict):
    group: NotRequired[str]
    estimated_monthly_savings: NotRequired[float]
    recommendation_count: NotRequired[int]
