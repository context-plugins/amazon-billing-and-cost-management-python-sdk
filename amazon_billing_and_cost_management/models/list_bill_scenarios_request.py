from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_timestamp import FilterTimestamp, FilterTimestampDict
from .list_bill_scenarios_filter import ListBillScenariosFilter, ListBillScenariosFilterDict


class ListBillScenariosRequest(SdkBaseModel):
    filters: Optional[list[ListBillScenariosFilter]] = UNSET
    """Filters to apply to the list of bill scenarios."""

    created_at_filter: Optional[FilterTimestamp] = Field(default=UNSET, alias="createdAtFilter")
    expires_at_filter: Optional[FilterTimestamp] = Field(default=UNSET, alias="expiresAtFilter")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return per page."""


class ListBillScenariosRequestDict(TypedDict):
    filters: NotRequired[list[ListBillScenariosFilterDict]]
    created_at_filter: NotRequired[FilterTimestampDict]
    expires_at_filter: NotRequired[FilterTimestampDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
