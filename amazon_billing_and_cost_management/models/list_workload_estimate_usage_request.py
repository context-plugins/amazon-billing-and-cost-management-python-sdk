from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_usage_filter import ListUsageFilter, ListUsageFilterDict


class ListWorkloadEstimateUsageRequest(SdkBaseModel):
    workload_estimate_id: str = Field(alias="workloadEstimateId")
    """The unique identifier of the workload estimate to list usage for."""

    filters: Optional[list[ListUsageFilter]] = UNSET
    """Filters to apply to the list of usage items."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return per page."""


class ListWorkloadEstimateUsageRequestDict(TypedDict):
    workload_estimate_id: str
    filters: NotRequired[list[ListUsageFilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
