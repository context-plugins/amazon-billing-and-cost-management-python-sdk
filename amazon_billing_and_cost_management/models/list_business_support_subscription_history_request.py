from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListBusinessSupportSubscriptionHistoryRequest(SdkBaseModel):
    billing_month: Optional[str] = Field(default=UNSET, alias="billingMonth")
    """The billing month to retrieve subscription contracts for, in YYYY-MM format. If you don't specify a value,
    defaults to the current month."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The account ID to filter results to a specific account. If you don't specify a value, the response includes
    subscription history for all accounts."""

    start_date: Optional[str] = Field(default=UNSET, alias="startDate")
    """The start date to filter subscription contracts from."""

    end_date: Optional[str] = Field(default=UNSET, alias="endDate")
    """The end date to filter subscription contracts to."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return per page. Default is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next page of results."""


class ListBusinessSupportSubscriptionHistoryRequestDict(TypedDict):
    billing_month: NotRequired[str]
    account_id: NotRequired[str]
    start_date: NotRequired[str]
    end_date: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
