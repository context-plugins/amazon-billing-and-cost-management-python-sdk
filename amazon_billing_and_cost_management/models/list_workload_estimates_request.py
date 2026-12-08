from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_timestamp import FilterTimestamp, FilterTimestampDict
from .list_workload_estimates_filter import ListWorkloadEstimatesFilter, ListWorkloadEstimatesFilterDict


class ListWorkloadEstimatesRequest(SdkBaseModel):
    created_at_filter: Optional[FilterTimestamp] = Field(default=UNSET, alias="createdAtFilter")
    expires_at_filter: Optional[FilterTimestamp] = Field(default=UNSET, alias="expiresAtFilter")
    filters: Optional[list[ListWorkloadEstimatesFilter]] = UNSET
    """Filters to apply to the list of workload estimates."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return per page."""


class ListWorkloadEstimatesRequestDict(TypedDict):
    created_at_filter: NotRequired[FilterTimestampDict]
    expires_at_filter: NotRequired[FilterTimestampDict]
    filters: NotRequired[list[ListWorkloadEstimatesFilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
