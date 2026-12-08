from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteBudgetRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The accountId that is associated with the budget that you want to delete."""

    budget_name: str = Field(alias="BudgetName")
    """The name of the budget that you want to delete."""


class DeleteBudgetRequestDict(TypedDict):
    account_id: str
    budget_name: str
