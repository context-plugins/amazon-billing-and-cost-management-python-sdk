from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_estimate_input_usage_modification_summary import (
    BillEstimateInputUsageModificationSummary,
    BillEstimateInputUsageModificationSummaryDict,
)


class ListBillEstimateInputUsageModificationsResponse(SdkBaseModel):
    items: Optional[list[BillEstimateInputUsageModificationSummary]] = UNSET
    """The list of input usage modifications associated with the bill estimate."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results, if any."""


class ListBillEstimateInputUsageModificationsResponseDict(TypedDict):
    items: NotRequired[list[BillEstimateInputUsageModificationSummaryDict]]
    next_token: NotRequired[str]
