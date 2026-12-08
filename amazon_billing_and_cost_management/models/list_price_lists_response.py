from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .price_list import PriceList, PriceListDict


class ListPriceListsResponse(SdkBaseModel):
    price_lists: Optional[list[PriceList]] = Field(default=UNSET, alias="PriceLists")
    """The type of price list references that match your request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that indicates the next set of results to retrieve."""


class ListPriceListsResponseDict(TypedDict):
    price_lists: NotRequired[list[PriceListDict]]
    next_token: NotRequired[str]
