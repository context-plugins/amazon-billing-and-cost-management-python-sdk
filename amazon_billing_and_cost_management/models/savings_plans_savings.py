from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SavingsPlansSavings(SdkBaseModel):
    net_savings: Optional[str] = Field(default=UNSET, alias="NetSavings")
    """The savings amount that you're accumulating for the usage that's covered by a Savings Plans, when compared to the
    On-Demand equivalent of the same usage."""

    on_demand_cost_equivalent: Optional[str] = Field(default=UNSET, alias="OnDemandCostEquivalent")
    """How much the amount that the usage would have cost if it was accrued at the On-Demand rate."""


class SavingsPlansSavingsDict(TypedDict):
    net_savings: NotRequired[str]
    on_demand_cost_equivalent: NotRequired[str]
