from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_estimate_line_item_summary import BillEstimateLineItemSummary, BillEstimateLineItemSummaryDict


class ListBillEstimateLineItemsResponse(SdkBaseModel):
    items: Optional[list[BillEstimateLineItemSummary]] = UNSET
    """The list of line items associated with the bill estimate."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results, if any."""


class ListBillEstimateLineItemsResponseDict(TypedDict):
    items: NotRequired[list[BillEstimateLineItemSummaryDict]]
    next_token: NotRequired[str]
