from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .budget_performance_history import BudgetPerformanceHistory, BudgetPerformanceHistoryDict


class DescribeBudgetPerformanceHistoryResponse(SdkBaseModel):
    budget_performance_history: Optional[BudgetPerformanceHistory] = Field(
        default=UNSET, alias="BudgetPerformanceHistory"
    )
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")


class DescribeBudgetPerformanceHistoryResponseDict(TypedDict):
    budget_performance_history: NotRequired[BudgetPerformanceHistoryDict]
    next_token: NotRequired[str]
