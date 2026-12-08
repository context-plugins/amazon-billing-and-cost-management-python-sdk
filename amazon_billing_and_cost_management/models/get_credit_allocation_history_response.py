from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credit_allocation_history_entry import CreditAllocationHistoryEntry, CreditAllocationHistoryEntryDict


class GetCreditAllocationHistoryResponse(SdkBaseModel):
    credit_allocation_history_list: Optional[list[CreditAllocationHistoryEntry]] = Field(
        default=UNSET, alias="creditAllocationHistoryList"
    )
    """Allocation entries sorted by billingMonth in descending order."""

    partial_results: bool = Field(alias="partialResults")
    """true when data could not be retrieved for one or more billing months. The failedMonths field lists which months
    are missing."""

    failed_months: Optional[list[str]] = Field(default=UNSET, alias="failedMonths")
    """Billing months in YYYY-MM format that failed to return data. Non-empty only when partialResults is true."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token. Present when more pages are available; null when there are no more results."""


class GetCreditAllocationHistoryResponseDict(TypedDict):
    credit_allocation_history_list: NotRequired[list[CreditAllocationHistoryEntryDict]]
    partial_results: bool
    failed_months: NotRequired[list[str]]
    next_token: NotRequired[str]
