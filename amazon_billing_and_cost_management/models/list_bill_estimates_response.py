from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_estimate_summary import BillEstimateSummary, BillEstimateSummaryDict


class ListBillEstimatesResponse(SdkBaseModel):
    items: Optional[list[BillEstimateSummary]] = UNSET
    """The list of bill estimates for the account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results, if any."""


class ListBillEstimatesResponseDict(TypedDict):
    items: NotRequired[list[BillEstimateSummaryDict]]
    next_token: NotRequired[str]
