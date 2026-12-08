from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SavingsPlansPricing(SdkBaseModel):
    monthly_savings_plans_eligible_cost: Optional[float] = Field(default=UNSET, alias="monthlySavingsPlansEligibleCost")
    """The cost of paying for the recommended Savings Plans monthly."""

    estimated_monthly_commitment: Optional[float] = Field(default=UNSET, alias="estimatedMonthlyCommitment")
    """Estimated monthly commitment for the Savings Plans."""

    savings_percentage: Optional[float] = Field(default=UNSET, alias="savingsPercentage")
    """Estimated savings as a percentage of your overall costs after buying the Savings Plans."""

    estimated_on_demand_cost: Optional[float] = Field(default=UNSET, alias="estimatedOnDemandCost")
    """Estimated On-Demand cost you will pay after buying the Savings Plans."""


class SavingsPlansPricingDict(TypedDict):
    monthly_savings_plans_eligible_cost: NotRequired[float]
    estimated_monthly_commitment: NotRequired[float]
    savings_percentage: NotRequired[float]
    estimated_on_demand_cost: NotRequired[float]
