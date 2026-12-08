from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SavingsPlansCoverageData(SdkBaseModel):
    spend_covered_by_savings_plans: Optional[str] = Field(default=UNSET, alias="SpendCoveredBySavingsPlans")
    """The amount of your Amazon Web Services usage that's covered by a Savings Plans."""

    on_demand_cost: Optional[str] = Field(default=UNSET, alias="OnDemandCost")
    """The cost of your Amazon Web Services usage at the public On-Demand rate."""

    total_cost: Optional[str] = Field(default=UNSET, alias="TotalCost")
    """The total cost of your Amazon Web Services usage, regardless of your purchase option."""

    coverage_percentage: Optional[str] = Field(default=UNSET, alias="CoveragePercentage")
    """The percentage of your existing Savings Plans covered usage, divided by all of your eligible Savings Plans usage
    in an account (or set of accounts)."""


class SavingsPlansCoverageDataDict(TypedDict):
    spend_covered_by_savings_plans: NotRequired[str]
    on_demand_cost: NotRequired[str]
    total_cost: NotRequired[str]
    coverage_percentage: NotRequired[str]
