from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_optimization_hub_time_period import CostOptimizationHubTimePeriod, CostOptimizationHubTimePeriodDict
from .enums.granularity_list_efficiency_metrics_request import GranularityListEfficiencyMetricsRequestOrStr
from .order_by import OrderBy, OrderByDict


class ListEfficiencyMetricsRequest(SdkBaseModel):
    group_by: Optional[str] = Field(default=UNSET, alias="groupBy")
    """The dimension by which to group the cost efficiency metrics. Valid values include account ID, Amazon Web Services
    Region. When no grouping is specified, metrics are aggregated across all resources in the specified time period."""

    granularity: GranularityListEfficiencyMetricsRequestOrStr
    """The time granularity for the cost efficiency metrics. Specify Daily for metrics aggregated by day, or Monthly for
    metrics aggregated by month."""

    time_period: CostOptimizationHubTimePeriod = Field(alias="timePeriod")
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of groups to return in the response. Valid values range from 0 to 1000. Use in conjunction
    with nextToken to paginate through results when the total number of groups exceeds this limit."""

    order_by: Optional[OrderBy] = Field(default=UNSET, alias="orderBy")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next page of results. This value is returned in the response when the number of groups
    exceeds the specified maxResults value."""


class ListEfficiencyMetricsRequestDict(TypedDict):
    group_by: NotRequired[str]
    granularity: GranularityListEfficiencyMetricsRequestOrStr
    time_period: CostOptimizationHubTimePeriodDict
    max_results: NotRequired[int]
    order_by: NotRequired[OrderByDict]
    next_token: NotRequired[str]
