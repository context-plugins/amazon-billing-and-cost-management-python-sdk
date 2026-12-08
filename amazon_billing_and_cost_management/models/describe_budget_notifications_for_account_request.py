from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeBudgetNotificationsForAccountRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An integer that represents how many budgets a paginated response contains. The default is 50."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")


class DescribeBudgetNotificationsForAccountRequestDict(TypedDict):
    account_id: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
