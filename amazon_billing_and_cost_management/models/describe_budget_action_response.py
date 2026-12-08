from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .action import Action, ActionDict


class DescribeBudgetActionResponse(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    budget_name: str = Field(alias="BudgetName")
    action: Action = Field(alias="Action")


class DescribeBudgetActionResponseDict(TypedDict):
    account_id: str
    budget_name: str
    action: ActionDict
