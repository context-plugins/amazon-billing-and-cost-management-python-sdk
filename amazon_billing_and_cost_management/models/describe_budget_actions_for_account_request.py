from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeBudgetActionsForAccountRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")


class DescribeBudgetActionsForAccountRequestDict(TypedDict):
    account_id: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
