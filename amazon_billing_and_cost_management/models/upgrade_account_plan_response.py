from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.account_plan_status_upgrade_account_plan_response import AccountPlanStatusUpgradeAccountPlanResponseOrStr
from .enums.account_plan_type_upgrade_account_plan_response import AccountPlanTypeUpgradeAccountPlanResponseOrStr


class UpgradeAccountPlanResponse(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """A unique identifier that identifies the account."""

    account_plan_type: AccountPlanTypeUpgradeAccountPlanResponseOrStr = Field(alias="accountPlanType")
    """The type of plan for the account."""

    account_plan_status: AccountPlanStatusUpgradeAccountPlanResponseOrStr = Field(alias="accountPlanStatus")
    """This indicates the latest state of the account plan within its lifecycle."""


class UpgradeAccountPlanResponseDict(TypedDict):
    account_id: str
    account_plan_type: AccountPlanTypeUpgradeAccountPlanResponseOrStr
    account_plan_status: AccountPlanStatusUpgradeAccountPlanResponseOrStr
