from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_allocation_tag_backfill_request import CostAllocationTagBackfillRequest, CostAllocationTagBackfillRequestDict


class ListCostAllocationTagBackfillHistoryResponse(SdkBaseModel):
    backfill_requests: Optional[list[CostAllocationTagBackfillRequest]] = Field(default=UNSET, alias="BackfillRequests")
    """The list of historical cost allocation tag backfill requests."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""


class ListCostAllocationTagBackfillHistoryResponseDict(TypedDict):
    backfill_requests: NotRequired[list[CostAllocationTagBackfillRequestDict]]
    next_token: NotRequired[str]
