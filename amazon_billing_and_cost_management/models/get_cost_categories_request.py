from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .expression import Expression, ExpressionDict
from .sort_definition import SortDefinition, SortDefinitionDict


class GetCostCategoriesRequest(SdkBaseModel):
    search_string: Optional[str] = Field(default=UNSET, alias="SearchString")
    """The value that you want to search the filter values for. If you don't specify a CostCategoryName, SearchString is
    used to filter cost category names that match the SearchString pattern. If you specify a CostCategoryName,
    SearchString is used to filter cost category values that match the SearchString pattern."""

    time_period: DateInterval = Field(alias="TimePeriod")
    cost_category_name: Optional[str] = Field(default=UNSET, alias="CostCategoryName")
    filter: Optional[Expression] = Field(default=UNSET, alias="Filter")
    sort_by: Optional[list[SortDefinition]] = Field(default=UNSET, alias="SortBy")
    """The value that you sort the data by. The key represents the cost and usage metrics. The following values are
    supported: BlendedCost UnblendedCost AmortizedCost NetAmortizedCost NetUnblendedCost UsageQuantity
    NormalizedUsageAmount The supported key values for the SortOrder value are ASCENDING and DESCENDING. When you use
    the SortBy value, the NextPageToken and SearchString key values aren't supported."""

    billing_view_arn: Optional[str] = Field(default=UNSET, alias="BillingViewArn")
    """The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which
    particular billing view you want to interact with or retrieve information from when making API calls related to
    Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the
    ListBillingViews API."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """This field is only used when the SortBy value is provided in the request. The maximum number of objects that are
    returned for this request. If MaxResults isn't specified with the SortBy value, the request returns 1000 results as
    the default value for this parameter. For GetCostCategories, MaxResults has an upper quota of 1000."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """If the number of objects that are still available for retrieval exceeds the quota, Amazon Web Services returns a
    NextPageToken value in the response. To retrieve the next batch of objects, provide the NextPageToken from the
    previous call in your next request."""


class GetCostCategoriesRequestDict(TypedDict):
    search_string: NotRequired[str]
    time_period: DateIntervalDict
    cost_category_name: NotRequired[str]
    filter: NotRequired[ExpressionDict]
    sort_by: NotRequired[list[SortDefinitionDict]]
    billing_view_arn: NotRequired[str]
    max_results: NotRequired[int]
    next_page_token: NotRequired[str]
