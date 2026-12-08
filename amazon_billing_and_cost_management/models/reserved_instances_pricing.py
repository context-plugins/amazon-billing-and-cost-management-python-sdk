from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReservedInstancesPricing(SdkBaseModel):
    estimated_on_demand_cost: Optional[float] = Field(default=UNSET, alias="estimatedOnDemandCost")
    """The remaining On-Demand cost estimated to not be covered by the recommended reserved instance, over the length of
    the lookback period."""

    monthly_reservation_eligible_cost: Optional[float] = Field(default=UNSET, alias="monthlyReservationEligibleCost")
    """The cost of paying for the recommended reserved instance monthly."""

    savings_percentage: Optional[float] = Field(default=UNSET, alias="savingsPercentage")
    """The savings percentage relative to the total On-Demand costs that are associated with this instance."""

    estimated_monthly_amortized_reservation_cost: Optional[float] = Field(
        default=UNSET, alias="estimatedMonthlyAmortizedReservationCost"
    )
    """The estimated cost of your recurring monthly fees for the recommended reserved instance across the month."""


class ReservedInstancesPricingDict(TypedDict):
    estimated_on_demand_cost: NotRequired[float]
    monthly_reservation_eligible_cost: NotRequired[float]
    savings_percentage: NotRequired[float]
    estimated_monthly_amortized_reservation_cost: NotRequired[float]
