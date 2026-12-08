from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_estimate_commitment_summary import BillEstimateCommitmentSummary, BillEstimateCommitmentSummaryDict


class ListBillEstimateCommitmentsResponse(SdkBaseModel):
    items: Optional[list[BillEstimateCommitmentSummary]] = UNSET
    """The list of commitments associated with the bill estimate."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results, if any."""


class ListBillEstimateCommitmentsResponseDict(TypedDict):
    items: NotRequired[list[BillEstimateCommitmentSummaryDict]]
    next_token: NotRequired[str]
