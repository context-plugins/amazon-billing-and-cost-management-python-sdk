from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .time_period import TimePeriod, TimePeriodDict


class DescribeBudgetPerformanceHistoryRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    budget_name: str = Field(alias="BudgetName")
    time_period: Optional[TimePeriod] = Field(default=UNSET, alias="TimePeriod")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")


class DescribeBudgetPerformanceHistoryRequestDict(TypedDict):
    account_id: str
    budget_name: str
    time_period: NotRequired[TimePeriodDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
