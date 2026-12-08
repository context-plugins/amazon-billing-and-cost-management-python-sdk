from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .comparison_metric_value import ComparisonMetricValue, ComparisonMetricValueDict
from .cost_and_usage_comparison import CostAndUsageComparison, CostAndUsageComparisonDict


class GetCostAndUsageComparisonsResponse(SdkBaseModel):
    cost_and_usage_comparisons: Optional[list[CostAndUsageComparison]] = Field(
        default=UNSET, alias="CostAndUsageComparisons"
    )
    """An array of comparison results showing cost and usage metrics between BaselineTimePeriod and
    ComparisonTimePeriod."""

    total_cost_and_usage: Optional[dict[str, ComparisonMetricValue]] = Field(default=UNSET, alias="TotalCostAndUsage")
    """A summary of the total cost and usage, comparing amounts between BaselineTimePeriod and ComparisonTimePeriod and
    their differences. This total represents the aggregate total across all paginated results, if the response spans
    multiple pages."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of paginated results."""


class GetCostAndUsageComparisonsResponseDict(TypedDict):
    cost_and_usage_comparisons: NotRequired[list[CostAndUsageComparisonDict]]
    total_cost_and_usage: NotRequired[dict[str, ComparisonMetricValueDict]]
    next_page_token: NotRequired[str]
