from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommendation_summary import RecommendationSummary, RecommendationSummaryDict
from .summary_metrics_result import SummaryMetricsResult, SummaryMetricsResultDict


class ListRecommendationSummariesResponse(SdkBaseModel):
    estimated_total_deduped_savings: Optional[float] = Field(default=UNSET, alias="estimatedTotalDedupedSavings")
    """The total overall savings for the aggregated view."""

    items: Optional[list[RecommendationSummary]] = UNSET
    """A list of all savings recommendations."""

    group_by: Optional[str] = Field(default=UNSET, alias="groupBy")
    """The dimension used to group the recommendations by."""

    currency_code: Optional[str] = Field(default=UNSET, alias="currencyCode")
    """The currency code used for the recommendation."""

    metrics: Optional[SummaryMetricsResult] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results."""


class ListRecommendationSummariesResponseDict(TypedDict):
    estimated_total_deduped_savings: NotRequired[float]
    items: NotRequired[list[RecommendationSummaryDict]]
    group_by: NotRequired[str]
    currency_code: NotRequired[str]
    metrics: NotRequired[SummaryMetricsResultDict]
    next_token: NotRequired[str]
