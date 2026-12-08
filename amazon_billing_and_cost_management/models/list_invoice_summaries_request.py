from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invoice_summaries_filter import InvoiceSummariesFilter, InvoiceSummariesFilterDict
from .invoice_summaries_selector import InvoiceSummariesSelector, InvoiceSummariesSelectorDict


class ListInvoiceSummariesRequest(SdkBaseModel):
    selector: InvoiceSummariesSelector = Field(alias="Selector")
    filter: Optional[InvoiceSummariesFilter] = Field(default=UNSET, alias="Filter")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. (You received this token from a previous call.)"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of invoice summaries a paginated response can contain."""


class ListInvoiceSummariesRequestDict(TypedDict):
    selector: InvoiceSummariesSelectorDict
    filter: NotRequired[InvoiceSummariesFilterDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
