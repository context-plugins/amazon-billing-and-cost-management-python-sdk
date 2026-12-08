from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workload_estimate_usage_item import WorkloadEstimateUsageItem, WorkloadEstimateUsageItemDict


class ListWorkloadEstimateUsageResponse(SdkBaseModel):
    items: Optional[list[WorkloadEstimateUsageItem]] = UNSET
    """The list of usage items associated with the workload estimate."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results, if any."""


class ListWorkloadEstimateUsageResponseDict(TypedDict):
    items: NotRequired[list[WorkloadEstimateUsageItemDict]]
    next_token: NotRequired[str]
