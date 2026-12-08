from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invoice_summary import InvoiceSummary, InvoiceSummaryDict


class ListInvoiceSummariesResponse(SdkBaseModel):
    invoice_summaries: list[InvoiceSummary] = Field(alias="InvoiceSummaries")
    """List of key (summary level) invoice details without line item details."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next set of results, or null if there are no more results."""


class ListInvoiceSummariesResponseDict(TypedDict):
    invoice_summaries: list[InvoiceSummaryDict]
    next_token: NotRequired[str]
