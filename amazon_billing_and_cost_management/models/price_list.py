from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PriceList(SdkBaseModel):
    price_list_arn: Optional[str] = Field(default=UNSET, alias="PriceListArn")
    """The unique identifier that maps to where your Price List files are located. PriceListArn can be obtained from the
    ListPriceList response."""

    region_code: Optional[str] = Field(default=UNSET, alias="RegionCode")
    """This is used to filter the Price List by Amazon Web Services Region. For example, to get the price list only for
    the US East (N. Virginia) Region, use us-east-1. If nothing is specified, you retrieve price lists for all
    applicable Regions. The available RegionCode list can be retrieved from GetAttributeValues API."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The three alphabetical character ISO-4217 currency code the Price List files are denominated in."""

    file_formats: Optional[list[str]] = Field(default=UNSET, alias="FileFormats")
    """The format you want to retrieve your Price List files. The FileFormat can be obtained from the ListPriceList
    response."""


class PriceListDict(TypedDict):
    price_list_arn: NotRequired[str]
    region_code: NotRequired[str]
    currency_code: NotRequired[str]
    file_formats: NotRequired[list[str]]
