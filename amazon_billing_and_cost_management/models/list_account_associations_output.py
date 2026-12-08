from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_associations_list_element import AccountAssociationsListElement, AccountAssociationsListElementDict


class ListAccountAssociationsOutput(SdkBaseModel):
    linked_accounts: Optional[list[AccountAssociationsListElement]] = Field(default=UNSET, alias="LinkedAccounts")
    """The list of linked accounts in the payer account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that's used on subsequent calls to get accounts."""


class ListAccountAssociationsOutputDict(TypedDict):
    linked_accounts: NotRequired[list[AccountAssociationsListElementDict]]
    next_token: NotRequired[str]
