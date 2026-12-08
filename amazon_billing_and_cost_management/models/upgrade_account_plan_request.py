from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.account_plan_type_upgrade_account_plan_request import AccountPlanTypeUpgradeAccountPlanRequestOrStr


class UpgradeAccountPlanRequest(SdkBaseModel):
    account_plan_type: AccountPlanTypeUpgradeAccountPlanRequestOrStr = Field(alias="accountPlanType")
    """The target account plan type. This makes it explicit about the change and latest value of the accountPlanType."""


class UpgradeAccountPlanRequestDict(TypedDict):
    account_plan_type: AccountPlanTypeUpgradeAccountPlanRequestOrStr
