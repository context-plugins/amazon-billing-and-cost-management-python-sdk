from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_amount import CostAmount, CostAmountDict


class CostDifference(SdkBaseModel):
    historical_cost: Optional[CostAmount] = Field(default=UNSET, alias="historicalCost")
    estimated_cost: Optional[CostAmount] = Field(default=UNSET, alias="estimatedCost")


class CostDifferenceDict(TypedDict):
    historical_cost: NotRequired[CostAmountDict]
    estimated_cost: NotRequired[CostAmountDict]
