from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .budget import Budget, BudgetDict


class DescribeBudgetResponse(SdkBaseModel):
    budget: Optional[Budget] = Field(default=UNSET, alias="Budget")


class DescribeBudgetResponseDict(TypedDict):
    budget: NotRequired[BudgetDict]
