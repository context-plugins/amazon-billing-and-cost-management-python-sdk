from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ListPriceListsRequest(SdkBaseModel):
    service_code: str = Field(alias="ServiceCode")
    """The service code or the Savings Plans service code for the attributes that you want to retrieve. For example, to
    get the list of applicable Amazon EC2 price lists, use AmazonEC2. For a full list of service codes containing
    On-Demand and Reserved Instance (RI) pricing, use the DescribeServices API. To retrieve the Reserved Instance and
    Compute Savings Plans price lists, use ComputeSavingsPlans. To retrieve Machine Learning Savings Plans price lists,
    use MachineLearningSavingsPlans."""

    effective_date: RFC3339DateTime = Field(alias="EffectiveDate")
    """The date that the Price List file prices are effective from."""

    region_code: Optional[str] = Field(default=UNSET, alias="RegionCode")
    """This is used to filter the Price List by Amazon Web Services Region. For example, to get the price list only for
    the US East (N. Virginia) Region, use us-east-1. If nothing is specified, you retrieve price lists for all
    applicable Regions. The available RegionCode list can be retrieved from GetAttributeValues API."""

    currency_code: str = Field(alias="CurrencyCode")
    """The three alphabetical character ISO-4217 currency code that the Price List files are denominated in."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that indicates the next set of results that you want to retrieve."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in the response."""


class ListPriceListsRequestDict(TypedDict):
    service_code: str
    effective_date: RFC3339DateTime
    region_code: NotRequired[str]
    currency_code: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
