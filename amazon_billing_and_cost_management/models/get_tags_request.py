from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .expression import Expression, ExpressionDict
from .sort_definition import SortDefinition, SortDefinitionDict


class GetTagsRequest(SdkBaseModel):
    search_string: Optional[str] = Field(default=UNSET, alias="SearchString")
    """The value that you want to search for."""

    time_period: DateInterval = Field(alias="TimePeriod")
    tag_key: Optional[str] = Field(default=UNSET, alias="TagKey")
    """The key of the tag that you want to return values for."""

    filter: Optional[Expression] = Field(default=UNSET, alias="Filter")
    sort_by: Optional[list[SortDefinition]] = Field(default=UNSET, alias="SortBy")
    """The value that you want to sort the data by. The key represents cost and usage metrics. The following values are
    supported: BlendedCost UnblendedCost AmortizedCost NetAmortizedCost NetUnblendedCost UsageQuantity
    NormalizedUsageAmount The supported values for SortOrder are ASCENDING and DESCENDING. When you use SortBy,
    NextPageToken and SearchString aren't supported."""

    billing_view_arn: Optional[str] = Field(default=UNSET, alias="BillingViewArn")
    """The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which
    particular billing view you want to interact with or retrieve information from when making API calls related to
    Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the
    ListBillingViews API."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """This field is only used when SortBy is provided in the request. The maximum number of objects that are returned
    for this request. If MaxResults isn't specified with SortBy, the request returns 1000 results as the default value
    for this parameter. For GetTags, MaxResults has an upper quota of 1000."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""


class GetTagsRequestDict(TypedDict):
    search_string: NotRequired[str]
    time_period: DateIntervalDict
    tag_key: NotRequired[str]
    filter: NotRequired[ExpressionDict]
    sort_by: NotRequired[list[SortDefinitionDict]]
    billing_view_arn: NotRequired[str]
    max_results: NotRequired[int]
    next_page_token: NotRequired[str]
