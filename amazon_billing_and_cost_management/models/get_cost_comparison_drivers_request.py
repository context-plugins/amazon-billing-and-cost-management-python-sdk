from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .expression import Expression, ExpressionDict
from .group_definition_aws_cost_explorer_service_operations_api import (
    GroupDefinitionAwsCostExplorerServiceOperationsApi,
    GroupDefinitionAwsCostExplorerServiceOperationsApiDict,
)


class GetCostComparisonDriversRequest(SdkBaseModel):
    billing_view_arn: Optional[str] = Field(default=UNSET, alias="BillingViewArn")
    """The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which
    particular billing view you want to interact with or retrieve information from when making API calls related to
    Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the
    ListBillingViews API."""

    baseline_time_period: DateInterval = Field(alias="BaselineTimePeriod")
    comparison_time_period: DateInterval = Field(alias="ComparisonTimePeriod")
    metric_for_comparison: str = Field(alias="MetricForComparison")
    """The cost and usage metric to compare. Valid values are AmortizedCost, BlendedCost, NetAmortizedCost,
    NetUnblendedCost, NormalizedUsageAmount, UnblendedCost, and UsageQuantity."""

    filter: Optional[Expression] = Field(default=UNSET, alias="Filter")
    group_by: Optional[list[GroupDefinitionAwsCostExplorerServiceOperationsApi]] = Field(default=UNSET, alias="GroupBy")
    """You can group results using the attributes DIMENSION, TAG, and COST_CATEGORY. Note that SERVICE and USAGE_TYPE
    dimensions are automatically included in the cost comparison drivers analysis."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results that are returned for the request."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of paginated results."""


class GetCostComparisonDriversRequestDict(TypedDict):
    billing_view_arn: NotRequired[str]
    baseline_time_period: DateIntervalDict
    comparison_time_period: DateIntervalDict
    metric_for_comparison: str
    filter: NotRequired[ExpressionDict]
    group_by: NotRequired[list[GroupDefinitionAwsCostExplorerServiceOperationsApiDict]]
    max_results: NotRequired[int]
    next_page_token: NotRequired[str]
