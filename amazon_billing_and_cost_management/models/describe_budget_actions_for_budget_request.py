from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeBudgetActionsForBudgetRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    budget_name: str = Field(alias="BudgetName")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")


class DescribeBudgetActionsForBudgetRequestDict(TypedDict):
    account_id: str
    budget_name: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
