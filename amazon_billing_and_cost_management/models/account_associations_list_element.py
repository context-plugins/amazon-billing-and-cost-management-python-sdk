from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountAssociationsListElement(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The associating array of account IDs."""

    billing_group_arn: Optional[str] = Field(default=UNSET, alias="BillingGroupArn")
    """The Billing Group Arn that the linked account is associated to."""

    account_name: Optional[str] = Field(default=UNSET, alias="AccountName")
    """The Amazon Web Services account name."""

    account_email: Optional[str] = Field(default=UNSET, alias="AccountEmail")
    """The Amazon Web Services account email."""


class AccountAssociationsListElementDict(TypedDict):
    account_id: NotRequired[str]
    billing_group_arn: NotRequired[str]
    account_name: NotRequired[str]
    account_email: NotRequired[str]
