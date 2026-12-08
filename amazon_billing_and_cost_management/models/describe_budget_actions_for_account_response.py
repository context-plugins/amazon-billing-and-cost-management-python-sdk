from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict


class DescribeBudgetActionsForAccountResponse(SdkBaseModel):
    actions: list[Action] = Field(alias="Actions")
    """A list of the budget action resources information."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")


class DescribeBudgetActionsForAccountResponseDict(TypedDict):
    actions: list[ActionDict]
    next_token: NotRequired[str]
