from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .budget import Budget, BudgetDict


class DescribeBudgetsResponse(SdkBaseModel):
    budgets: Optional[list[Budget]] = Field(default=UNSET, alias="Budgets")
    """A list of budgets."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token in the service response that indicates the next set of results that you can retrieve."""


class DescribeBudgetsResponseDict(TypedDict):
    budgets: NotRequired[list[BudgetDict]]
    next_token: NotRequired[str]
