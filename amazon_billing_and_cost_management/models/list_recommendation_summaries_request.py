from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.metric_list_recommendation_summaries_request import MetricListRecommendationSummariesRequestOrStr
from .filter import Filter, FilterDict


class ListRecommendationSummariesRequest(SdkBaseModel):
    filter: Optional[Filter] = UNSET
    group_by: str = Field(alias="groupBy")
    """The grouping of recommendations by a dimension."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of recommendations to be returned for the request."""

    metrics: Optional[list[MetricListRecommendationSummariesRequestOrStr]] = UNSET
    """Additional metrics to be returned for the request. The only valid value is savingsPercentage."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results."""


class ListRecommendationSummariesRequestDict(TypedDict):
    filter: NotRequired[FilterDict]
    group_by: str
    max_results: NotRequired[int]
    metrics: NotRequired[list[MetricListRecommendationSummariesRequestOrStr]]
    next_token: NotRequired[str]
