from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_estimate_input_commitment_modification_summary import (
    BillEstimateInputCommitmentModificationSummary,
    BillEstimateInputCommitmentModificationSummaryDict,
)


class ListBillEstimateInputCommitmentModificationsResponse(SdkBaseModel):
    items: Optional[list[BillEstimateInputCommitmentModificationSummary]] = UNSET
    """The list of input commitment modifications associated with the bill estimate."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results, if any."""


class ListBillEstimateInputCommitmentModificationsResponseDict(TypedDict):
    items: NotRequired[list[BillEstimateInputCommitmentModificationSummaryDict]]
    next_token: NotRequired[str]
