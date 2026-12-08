from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .enums.context import ContextOrStr
from .enums.dimension import DimensionOrStr
from .expression import Expression, ExpressionDict
from .sort_definition import SortDefinition, SortDefinitionDict


class GetDimensionValuesRequest(SdkBaseModel):
    search_string: Optional[str] = Field(default=UNSET, alias="SearchString")
    """The value that you want to search the filter values for."""

    time_period: DateInterval = Field(alias="TimePeriod")
    dimension: DimensionOrStr = Field(alias="Dimension")
    """The name of the dimension. Each Dimension is available for a different Context. For more information, see
    Context. LINK_ACCOUNT_NAME and SERVICE_CODE can only be used in CostCategoryRule. PRODUCT_ATTRIBUTE returns the
    product attribute keys that are available for your costs of supported services, or the values of the key that you
    specify in DimensionKey. PRODUCT_ATTRIBUTE is supported only in the COST_AND_USAGE context."""

    dimension_key: Optional[str] = Field(default=UNSET, alias="DimensionKey")
    """The product attribute key to return values for, such as model. If you omit DimensionKey or set it to an empty
    string, the response lists the product attribute keys that are available for your costs of supported services
    instead. For the supported services, see ProductAttributeValues. If you specify a key, the response lists the values
    of that key. If some of your costs have no value for the key, the response includes an empty-string value. Keys are
    case-sensitive, and a key that doesn't exist returns no values other than an empty string. You can specify
    DimensionKey only when Dimension is PROD"""

    context: Optional[ContextOrStr] = Field(default=UNSET, alias="Context")
    """The context for the call to GetDimensionValues. This can be RESERVATIONS or COST_AND_USAGE. The default value is
    COST_AND_USAGE. If the context is set to RESERVATIONS, the resulting dimension values can be used in the
    GetReservationUtilization operation. If the context is set to COST_AND_USAGE, the resulting dimension values can be
    used in the GetCostAndUsage operation. If you set the context to COST_AND_USAGE, you can use the following
    dimensions for searching: AZ - The Availability Zone. An example is us-east-1a. BILLING_ENTITY - The Amazon Web
    Services seller that your account is with. Poss"""

    filter: Optional[Expression] = Field(default=UNSET, alias="Filter")
    sort_by: Optional[list[SortDefinition]] = Field(default=UNSET, alias="SortBy")
    """The value that you want to sort the data by. The key represents cost and usage metrics. The following values are
    supported: BlendedCost UnblendedCost AmortizedCost NetAmortizedCost NetUnblendedCost UsageQuantity
    NormalizedUsageAmount The supported values for the SortOrder key are ASCENDING or DESCENDING. When you specify a
    SortBy paramater, the context must be COST_AND_USAGE. Further, when using SortBy, NextPageToken and SearchString
    aren't supported."""

    billing_view_arn: Optional[str] = Field(default=UNSET, alias="BillingViewArn")
    """The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which
    particular billing view you want to interact with or retrieve information from when making API calls related to
    Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the
    ListBillingViews API."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """This field is only used when SortBy is provided in the request. The maximum number of objects that are returned
    for this request. If MaxResults isn't specified with SortBy, the request returns 1000 results as the default value
    for this parameter. For GetDimensionValues, MaxResults has an upper limit of 1000."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""


class GetDimensionValuesRequestDict(TypedDict):
    search_string: NotRequired[str]
    time_period: DateIntervalDict
    dimension: DimensionOrStr
    dimension_key: NotRequired[str]
    context: NotRequired[ContextOrStr]
    filter: NotRequired[ExpressionDict]
    sort_by: NotRequired[list[SortDefinitionDict]]
    billing_view_arn: NotRequired[str]
    max_results: NotRequired[int]
    next_page_token: NotRequired[str]
