from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_pricing_filter import ApiPricingFilter, ApiPricingFilterDict


class GetProductsRequest(SdkBaseModel):
    service_code: str = Field(alias="ServiceCode")
    """The code for the service whose products you want to retrieve."""

    filters: Optional[list[ApiPricingFilter]] = Field(default=UNSET, alias="Filters")
    """The list of filters that limit the returned products. only products that match all filters are returned."""

    format_version: Optional[str] = Field(default=UNSET, alias="FormatVersion")
    """The format version that you want the response to be in. Valid values are: aws_v1"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that indicates the next set of results that you want to retrieve."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in the response."""


class GetProductsRequestDict(TypedDict):
    service_code: str
    filters: NotRequired[list[ApiPricingFilterDict]]
    format_version: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
