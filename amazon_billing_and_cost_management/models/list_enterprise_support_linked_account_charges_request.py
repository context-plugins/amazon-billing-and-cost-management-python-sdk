from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListEnterpriseSupportLinkedAccountChargesRequest(SdkBaseModel):
    billing_month: str = Field(alias="billingMonth")
    """The billing month in YYYY-MM format. This must be a month in the past."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The linked account ID to filter results to a specific account. If you don't specify a value, the response
    includes charges for all linked accounts."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return per page. Default is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next page of results."""


class ListEnterpriseSupportLinkedAccountChargesRequestDict(TypedDict):
    billing_month: str
    account_id: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
