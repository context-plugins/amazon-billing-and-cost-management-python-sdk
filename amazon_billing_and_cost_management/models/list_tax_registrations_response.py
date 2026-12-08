from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_details import AccountDetails, AccountDetailsDict


class ListTaxRegistrationsResponse(SdkBaseModel):
    account_details: list[AccountDetails] = Field(alias="accountDetails")
    """The list of account details. This contains account Ids and TRN Information for each of the linked accounts."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results."""


class ListTaxRegistrationsResponseDict(TypedDict):
    account_details: list[AccountDetailsDict]
    next_token: NotRequired[str]
