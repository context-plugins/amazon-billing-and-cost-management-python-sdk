from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_bill_estimate_line_items_filter import ListBillEstimateLineItemsFilter, ListBillEstimateLineItemsFilterDict


class ListBillEstimateLineItemsRequest(SdkBaseModel):
    bill_estimate_id: str = Field(alias="billEstimateId")
    """The unique identifier of the bill estimate to list line items for."""

    filters: Optional[list[ListBillEstimateLineItemsFilter]] = UNSET
    """Filters to apply to the list of line items."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return per page."""


class ListBillEstimateLineItemsRequestDict(TypedDict):
    bill_estimate_id: str
    filters: NotRequired[list[ListBillEstimateLineItemsFilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
