from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .spend import Spend, SpendDict
from .time_period import TimePeriod, TimePeriodDict


class BudgetedAndActualAmounts(SdkBaseModel):
    budgeted_amount: Optional[Spend] = Field(default=UNSET, alias="BudgetedAmount")
    actual_amount: Optional[Spend] = Field(default=UNSET, alias="ActualAmount")
    time_period: Optional[TimePeriod] = Field(default=UNSET, alias="TimePeriod")


class BudgetedAndActualAmountsDict(TypedDict):
    budgeted_amount: NotRequired[SpendDict]
    actual_amount: NotRequired[SpendDict]
    time_period: NotRequired[TimePeriodDict]
