from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_timestamp import FilterTimestamp, FilterTimestampDict
from .list_bill_estimates_filter import ListBillEstimatesFilter, ListBillEstimatesFilterDict


class ListBillEstimatesRequest(SdkBaseModel):
    filters: Optional[list[ListBillEstimatesFilter]] = UNSET
    """Filters to apply to the list of bill estimates."""

    created_at_filter: Optional[FilterTimestamp] = Field(default=UNSET, alias="createdAtFilter")
    expires_at_filter: Optional[FilterTimestamp] = Field(default=UNSET, alias="expiresAtFilter")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return per page."""


class ListBillEstimatesRequestDict(TypedDict):
    filters: NotRequired[list[ListBillEstimatesFilterDict]]
    created_at_filter: NotRequired[FilterTimestampDict]
    expires_at_filter: NotRequired[FilterTimestampDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
