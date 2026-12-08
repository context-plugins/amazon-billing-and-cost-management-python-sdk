from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .spend import Spend, SpendDict


class CalculatedSpend(SdkBaseModel):
    actual_spend: Spend = Field(alias="ActualSpend")
    forecasted_spend: Optional[Spend] = Field(default=UNSET, alias="ForecastedSpend")


class CalculatedSpendDict(TypedDict):
    actual_spend: SpendDict
    forecasted_spend: NotRequired[SpendDict]
