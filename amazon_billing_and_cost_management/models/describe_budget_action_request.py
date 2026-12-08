from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeBudgetActionRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    budget_name: str = Field(alias="BudgetName")
    action_id: str = Field(alias="ActionId")
    """A system-generated universally unique identifier (UUID) for the action."""


class DescribeBudgetActionRequestDict(TypedDict):
    account_id: str
    budget_name: str
    action_id: str
