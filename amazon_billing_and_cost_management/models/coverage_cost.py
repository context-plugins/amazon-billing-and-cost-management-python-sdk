from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoverageCost(SdkBaseModel):
    on_demand_cost: Optional[str] = Field(default=UNSET, alias="OnDemandCost")
    """How much an On-Demand Instance costs."""


class CoverageCostDict(TypedDict):
    on_demand_cost: NotRequired[str]
