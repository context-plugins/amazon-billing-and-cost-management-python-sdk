from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .linked_account_charge import LinkedAccountCharge, LinkedAccountChargeDict


class ListEnterpriseSupportLinkedAccountChargesResponse(SdkBaseModel):
    linked_account: list[LinkedAccountCharge] = Field(alias="linkedAccount")
    """The list of Enterprise Support charges per linked account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next page of results."""


class ListEnterpriseSupportLinkedAccountChargesResponseDict(TypedDict):
    linked_account: list[LinkedAccountChargeDict]
    next_token: NotRequired[str]
