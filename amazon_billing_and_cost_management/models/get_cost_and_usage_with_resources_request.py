from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .enums.granularity_get_cost_and_usage_with_resources_request import (
    GranularityGetCostAndUsageWithResourcesRequestOrStr,
)
from .expression import Expression, ExpressionDict
from .group_definition import GroupDefinition, GroupDefinitionDict


class GetCostAndUsageWithResourcesRequest(SdkBaseModel):
    time_period: DateInterval = Field(alias="TimePeriod")
    granularity: GranularityGetCostAndUsageWithResourcesRequestOrStr = Field(alias="Granularity")
    """Sets the Amazon Web Services cost granularity to MONTHLY, DAILY, or HOURLY. If Granularity isn't set, the
    response object doesn't include the Granularity, MONTHLY, DAILY, or HOURLY."""

    filter: Expression = Field(alias="Filter")
    metrics: Optional[list[str]] = Field(default=UNSET, alias="Metrics")
    """Which metrics are returned in the query. For more information about blended and unblended rates, see Why does the
    "blended" annotation appear on some line items in my bill?. Valid values are AmortizedCost, BlendedCost,
    NetAmortizedCost, NetUnblendedCost, NormalizedUsageAmount, UnblendedCost, and UsageQuantity. If you return the
    UsageQuantity metric, the service aggregates all usage numbers without taking the units into account. For example,
    if you aggregate usageQuantity across all of Amazon EC2, the results aren't meaningful because Amazon EC2 compute
    hours and data transfer are measured in d"""

    group_by: Optional[list[GroupDefinition]] = Field(default=UNSET, alias="GroupBy")
    """You can group Amazon Web Services costs using up to two different groups: DIMENSION, TAG, COST_CATEGORY, and
    PRODUCT_ATTRIBUTE. PRODUCT_ATTRIBUTE groups work the same way as in GetCostAndUsage. A PRODUCT_ATTRIBUTE group or a
    ProductAttributes filter doesn't meet the requirement to group by or filter by a ResourceId."""

    billing_view_arn: Optional[str] = Field(default=UNSET, alias="BillingViewArn")
    """The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which
    particular billing view you want to interact with or retrieve information from when making API calls related to
    Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the
    ListBillingViews API."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""


class GetCostAndUsageWithResourcesRequestDict(TypedDict):
    time_period: DateIntervalDict
    granularity: GranularityGetCostAndUsageWithResourcesRequestOrStr
    filter: ExpressionDict
    metrics: NotRequired[list[str]]
    group_by: NotRequired[list[GroupDefinitionDict]]
    billing_view_arn: NotRequired[str]
    next_page_token: NotRequired[str]
