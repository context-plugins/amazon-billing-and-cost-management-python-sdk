from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReservationAggregates(SdkBaseModel):
    utilization_percentage: Optional[str] = Field(default=UNSET, alias="UtilizationPercentage")
    """The percentage of reservation time that you used."""

    utilization_percentage_in_units: Optional[str] = Field(default=UNSET, alias="UtilizationPercentageInUnits")
    """The percentage of Amazon EC2 reservation time that you used. It's converted to normalized units. Normalized units
    are available only for Amazon EC2 usage after November 11, 2017."""

    purchased_hours: Optional[str] = Field(default=UNSET, alias="PurchasedHours")
    """How many reservation hours that you purchased."""

    purchased_units: Optional[str] = Field(default=UNSET, alias="PurchasedUnits")
    """The number of Amazon EC2 reservation hours that you purchased. It's converted to normalized units. Normalized
    units are available only for Amazon EC2 usage after November 11, 2017."""

    total_actual_hours: Optional[str] = Field(default=UNSET, alias="TotalActualHours")
    """The total number of reservation hours that you used."""

    total_actual_units: Optional[str] = Field(default=UNSET, alias="TotalActualUnits")
    """The total number of Amazon EC2 reservation hours that you used. It's converted to normalized units. Normalized
    units are available only for Amazon EC2 usage after November 11, 2017."""

    unused_hours: Optional[str] = Field(default=UNSET, alias="UnusedHours")
    """The number of reservation hours that you didn't use."""

    unused_units: Optional[str] = Field(default=UNSET, alias="UnusedUnits")
    """The number of Amazon EC2 reservation hours that you didn't use. It's converted to normalized units. Normalized
    units are available only for Amazon EC2 usage after November 11, 2017."""

    on_demand_cost_of_ri_hours_used: Optional[str] = Field(default=UNSET, alias="OnDemandCostOfRIHoursUsed")
    """How much your reservation costs if charged On-Demand rates."""

    net_ri_savings: Optional[str] = Field(default=UNSET, alias="NetRISavings")
    """How much you saved due to purchasing and utilizing reservation. Amazon Web Services calculates this by
    subtracting TotalAmortizedFee from OnDemandCostOfRIHoursUsed."""

    total_potential_ri_savings: Optional[str] = Field(default=UNSET, alias="TotalPotentialRISavings")
    """How much you might save if you use your entire reservation."""

    amortized_upfront_fee: Optional[str] = Field(default=UNSET, alias="AmortizedUpfrontFee")
    """The upfront cost of your reservation. It's amortized over the reservation period."""

    amortized_recurring_fee: Optional[str] = Field(default=UNSET, alias="AmortizedRecurringFee")
    """The monthly cost of your reservation. It's amortized over the reservation period."""

    total_amortized_fee: Optional[str] = Field(default=UNSET, alias="TotalAmortizedFee")
    """The total cost of your reservation. It's amortized over the reservation period."""

    ri_cost_for_unused_hours: Optional[str] = Field(default=UNSET, alias="RICostForUnusedHours")
    """The cost of unused hours for your reservation."""

    realized_savings: Optional[str] = Field(default=UNSET, alias="RealizedSavings")
    """The realized savings because of purchasing and using a reservation."""

    unrealized_savings: Optional[str] = Field(default=UNSET, alias="UnrealizedSavings")
    """The unrealized savings because of purchasing and using a reservation."""


class ReservationAggregatesDict(TypedDict):
    utilization_percentage: NotRequired[str]
    utilization_percentage_in_units: NotRequired[str]
    purchased_hours: NotRequired[str]
    purchased_units: NotRequired[str]
    total_actual_hours: NotRequired[str]
    total_actual_units: NotRequired[str]
    unused_hours: NotRequired[str]
    unused_units: NotRequired[str]
    on_demand_cost_of_ri_hours_used: NotRequired[str]
    net_ri_savings: NotRequired[str]
    total_potential_ri_savings: NotRequired[str]
    amortized_upfront_fee: NotRequired[str]
    amortized_recurring_fee: NotRequired[str]
    total_amortized_fee: NotRequired[str]
    ri_cost_for_unused_hours: NotRequired[str]
    realized_savings: NotRequired[str]
    unrealized_savings: NotRequired[str]
