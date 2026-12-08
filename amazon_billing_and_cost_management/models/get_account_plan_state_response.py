from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.account_plan_status import AccountPlanStatusOrStr
from .enums.account_plan_type import AccountPlanTypeOrStr
from .monetary_amount import MonetaryAmount, MonetaryAmountDict


class GetAccountPlanStateResponse(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """A unique identifier that identifies the account."""

    account_plan_type: AccountPlanTypeOrStr = Field(alias="accountPlanType")
    """The plan type for the account."""

    account_plan_status: AccountPlanStatusOrStr = Field(alias="accountPlanStatus")
    """The current status for the account plan."""

    account_plan_remaining_credits: Optional[MonetaryAmount] = Field(default=UNSET, alias="accountPlanRemainingCredits")
    account_plan_expiration_date: Optional[str] = Field(default=UNSET, alias="accountPlanExpirationDate")
    """The timestamp for when the current account plan expires."""


class GetAccountPlanStateResponseDict(TypedDict):
    account_id: str
    account_plan_type: AccountPlanTypeOrStr
    account_plan_status: AccountPlanStatusOrStr
    account_plan_remaining_credits: NotRequired[MonetaryAmountDict]
    account_plan_expiration_date: NotRequired[str]
