from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .time_period import TimePeriod, TimePeriodDict


class DescribeBudgetActionHistoriesRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    budget_name: str = Field(alias="BudgetName")
    action_id: str = Field(alias="ActionId")
    """A system-generated universally unique identifier (UUID) for the action."""

    time_period: Optional[TimePeriod] = Field(default=UNSET, alias="TimePeriod")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")


class DescribeBudgetActionHistoriesRequestDict(TypedDict):
    account_id: str
    budget_name: str
    action_id: str
    time_period: NotRequired[TimePeriodDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
