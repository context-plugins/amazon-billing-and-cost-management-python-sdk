from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_view_list_element import BillingViewListElement, BillingViewListElementDict


class ListBillingViewsResponse(SdkBaseModel):
    billing_views: list[BillingViewListElement] = Field(alias="billingViews")
    """A list of BillingViewListElement retrieved."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use on subsequent calls to list billing views."""


class ListBillingViewsResponseDict(TypedDict):
    billing_views: list[BillingViewListElementDict]
    next_token: NotRequired[str]
