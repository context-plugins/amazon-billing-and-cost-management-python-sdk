from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_account_associations_filter import ListAccountAssociationsFilter, ListAccountAssociationsFilterDict


class ListAccountAssociationsRequest(SdkBaseModel):
    billing_period: Optional[str] = Field(default=UNSET, alias="BillingPeriod")
    """The preferred billing period to get account associations."""

    filters: Optional[ListAccountAssociationsFilter] = Field(default=UNSET, alias="Filters")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that's used on subsequent calls to retrieve accounts."""


class ListAccountAssociationsRequestDict(TypedDict):
    billing_period: NotRequired[str]
    filters: NotRequired[ListAccountAssociationsFilterDict]
    next_token: NotRequired[str]
