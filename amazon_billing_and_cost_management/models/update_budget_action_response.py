from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .action import Action, ActionDict


class UpdateBudgetActionResponse(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    budget_name: str = Field(alias="BudgetName")
    old_action: Action = Field(alias="OldAction")
    new_action: Action = Field(alias="NewAction")


class UpdateBudgetActionResponseDict(TypedDict):
    account_id: str
    budget_name: str
    old_action: ActionDict
    new_action: ActionDict
