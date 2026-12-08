from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_history import ActionHistory, ActionHistoryDict


class DescribeBudgetActionHistoriesResponse(SdkBaseModel):
    action_histories: list[ActionHistory] = Field(alias="ActionHistories")
    """The historical record of the budget action resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")


class DescribeBudgetActionHistoriesResponseDict(TypedDict):
    action_histories: list[ActionHistoryDict]
    next_token: NotRequired[str]
