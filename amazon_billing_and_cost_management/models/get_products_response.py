from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetProductsResponse(SdkBaseModel):
    format_version: Optional[str] = Field(default=UNSET, alias="FormatVersion")
    """The format version of the response. For example, aws_v1."""

    price_list: Optional[list[str]] = Field(default=UNSET, alias="PriceList")
    """The list of products that match your filters. The list contains both the product metadata and the price
    information."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that indicates the next set of results to retrieve."""


class GetProductsResponseDict(TypedDict):
    format_version: NotRequired[str]
    price_list: NotRequired[list[str]]
    next_token: NotRequired[str]
