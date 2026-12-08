from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListBillEstimateInputCommitmentModificationsRequest(SdkBaseModel):
    bill_estimate_id: str = Field(alias="billEstimateId")
    """The unique identifier of the bill estimate to list input commitment modifications for."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return per page."""


class ListBillEstimateInputCommitmentModificationsRequestDict(TypedDict):
    bill_estimate_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
