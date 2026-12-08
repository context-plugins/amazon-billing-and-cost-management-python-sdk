from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_billing_groups_filter import ListBillingGroupsFilter, ListBillingGroupsFilterDict


class ListBillingGroupsRequest(SdkBaseModel):
    billing_period: Optional[str] = Field(default=UNSET, alias="BillingPeriod")
    """The preferred billing period to get billing groups."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of billing groups to retrieve."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that's used on subsequent calls to get billing groups."""

    filters: Optional[ListBillingGroupsFilter] = Field(default=UNSET, alias="Filters")


class ListBillingGroupsRequestDict(TypedDict):
    billing_period: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[ListBillingGroupsFilterDict]
