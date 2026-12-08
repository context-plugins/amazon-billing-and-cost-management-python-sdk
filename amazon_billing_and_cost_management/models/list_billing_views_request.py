from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .active_time_range import ActiveTimeRange, ActiveTimeRangeDict
from .enums.billing_view_type_list_billing_views_request import BillingViewTypeListBillingViewsRequestOrStr
from .string_search import StringSearch, StringSearchDict


class ListBillingViewsRequest(SdkBaseModel):
    active_time_range: Optional[ActiveTimeRange] = Field(default=UNSET, alias="activeTimeRange")
    arns: Optional[list[str]] = UNSET
    """The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view."""

    billing_view_types: Optional[list[BillingViewTypeListBillingViewsRequestOrStr]] = Field(
        default=UNSET, alias="billingViewTypes"
    )
    """The type of billing view."""

    names: Optional[list[StringSearch]] = UNSET
    """Filters the list of billing views by name. You can specify search criteria to match billing view names based on
    the search option provided."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="ownerAccountId")
    """The list of owners of the billing view."""

    source_account_id: Optional[str] = Field(default=UNSET, alias="sourceAccountId")
    """Filters the results to include only billing views that use the specified account as a source."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of billing views to retrieve. Default is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that is used on subsequent calls to list billing views."""


class ListBillingViewsRequestDict(TypedDict):
    active_time_range: NotRequired[ActiveTimeRangeDict]
    arns: NotRequired[list[str]]
    billing_view_types: NotRequired[list[BillingViewTypeListBillingViewsRequestOrStr]]
    names: NotRequired[list[StringSearchDict]]
    owner_account_id: NotRequired[str]
    source_account_id: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
