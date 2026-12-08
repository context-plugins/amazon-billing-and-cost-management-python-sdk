from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .budget import Budget, BudgetDict


class UpdateBudgetRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The accountId that is associated with the budget that you want to update."""

    new_budget: Budget = Field(alias="NewBudget")


class UpdateBudgetRequestDict(TypedDict):
    account_id: str
    new_budget: BudgetDict
