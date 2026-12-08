from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workload_estimate_summary import WorkloadEstimateSummary, WorkloadEstimateSummaryDict


class ListWorkloadEstimatesResponse(SdkBaseModel):
    items: Optional[list[WorkloadEstimateSummary]] = UNSET
    """The list of workload estimates for the account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results, if any."""


class ListWorkloadEstimatesResponseDict(TypedDict):
    items: NotRequired[list[WorkloadEstimateSummaryDict]]
    next_token: NotRequired[str]
