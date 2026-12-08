from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_custom_line_items_filter import ListCustomLineItemsFilter, ListCustomLineItemsFilterDict


class ListCustomLineItemsRequest(SdkBaseModel):
    billing_period: Optional[str] = Field(default=UNSET, alias="BillingPeriod")
    """The preferred billing period to get custom line items (FFLIs)."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of billing groups to retrieve."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that's used on subsequent calls to get custom line items (FFLIs)."""

    filters: Optional[ListCustomLineItemsFilter] = Field(default=UNSET, alias="Filters")


class ListCustomLineItemsRequestDict(TypedDict):
    billing_period: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[ListCustomLineItemsFilterDict]
