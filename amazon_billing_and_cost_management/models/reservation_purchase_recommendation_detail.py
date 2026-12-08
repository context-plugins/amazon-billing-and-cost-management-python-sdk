from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_details import InstanceDetails, InstanceDetailsDict
from .reserved_capacity_details import ReservedCapacityDetails, ReservedCapacityDetailsDict


class ReservationPurchaseRecommendationDetail(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The account that this Reserved Instance (RI) recommendation is for."""

    instance_details: Optional[InstanceDetails] = Field(default=UNSET, alias="InstanceDetails")
    recommended_number_of_instances_to_purchase: Optional[str] = Field(
        default=UNSET, alias="RecommendedNumberOfInstancesToPurchase"
    )
    """The number of instances that Amazon Web Services recommends that you purchase."""

    recommended_normalized_units_to_purchase: Optional[str] = Field(
        default=UNSET, alias="RecommendedNormalizedUnitsToPurchase"
    )
    """The number of normalized units that Amazon Web Services recommends that you purchase."""

    minimum_number_of_instances_used_per_hour: Optional[str] = Field(
        default=UNSET, alias="MinimumNumberOfInstancesUsedPerHour"
    )
    """The minimum number of instances that you used in an hour during the historical period. Amazon Web Services uses
    this to calculate your recommended reservation purchases."""

    minimum_normalized_units_used_per_hour: Optional[str] = Field(
        default=UNSET, alias="MinimumNormalizedUnitsUsedPerHour"
    )
    """The minimum number of normalized units that you used in an hour during the historical period. Amazon Web Services
    uses this to calculate your recommended reservation purchases."""

    maximum_number_of_instances_used_per_hour: Optional[str] = Field(
        default=UNSET, alias="MaximumNumberOfInstancesUsedPerHour"
    )
    """The maximum number of instances that you used in an hour during the historical period. Amazon Web Services uses
    this to calculate your recommended reservation purchases."""

    maximum_normalized_units_used_per_hour: Optional[str] = Field(
        default=UNSET, alias="MaximumNormalizedUnitsUsedPerHour"
    )
    """The maximum number of normalized units that you used in an hour during the historical period. Amazon Web Services
    uses this to calculate your recommended reservation purchases."""

    average_number_of_instances_used_per_hour: Optional[str] = Field(
        default=UNSET, alias="AverageNumberOfInstancesUsedPerHour"
    )
    """The average number of instances that you used in an hour during the historical period. Amazon Web Services uses
    this to calculate your recommended reservation purchases."""

    average_normalized_units_used_per_hour: Optional[str] = Field(
        default=UNSET, alias="AverageNormalizedUnitsUsedPerHour"
    )
    """The average number of normalized units that you used in an hour during the historical period. Amazon Web Services
    uses this to calculate your recommended reservation purchases."""

    average_utilization: Optional[str] = Field(default=UNSET, alias="AverageUtilization")
    """The average utilization of your instances. Amazon Web Services uses this to calculate your recommended
    reservation purchases."""

    estimated_break_even_in_months: Optional[str] = Field(default=UNSET, alias="EstimatedBreakEvenInMonths")
    """How long Amazon Web Services estimates that it takes for this instance to start saving you money, in months."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency code that Amazon Web Services used to calculate the costs for this instance."""

    estimated_monthly_savings_amount: Optional[str] = Field(default=UNSET, alias="EstimatedMonthlySavingsAmount")
    """How much Amazon Web Services estimates that this specific recommendation might save you in a month."""

    estimated_monthly_savings_percentage: Optional[str] = Field(
        default=UNSET, alias="EstimatedMonthlySavingsPercentage"
    )
    """How much Amazon Web Services estimates that this specific recommendation might save you in a month, as a
    percentage of your overall costs."""

    estimated_monthly_on_demand_cost: Optional[str] = Field(default=UNSET, alias="EstimatedMonthlyOnDemandCost")
    """How much Amazon Web Services estimates that you spend on On-Demand Instances in a month."""

    estimated_reservation_cost_for_lookback_period: Optional[str] = Field(
        default=UNSET, alias="EstimatedReservationCostForLookbackPeriod"
    )
    """How much Amazon Web Services estimates that you might spend for all usage during the specified historical period
    if you had a reservation."""

    upfront_cost: Optional[str] = Field(default=UNSET, alias="UpfrontCost")
    """How much purchasing this instance costs you upfront."""

    recurring_standard_monthly_cost: Optional[str] = Field(default=UNSET, alias="RecurringStandardMonthlyCost")
    """How much purchasing this instance costs you on a monthly basis."""

    reserved_capacity_details: Optional[ReservedCapacityDetails] = Field(default=UNSET, alias="ReservedCapacityDetails")
    recommended_number_of_capacity_units_to_purchase: Optional[str] = Field(
        default=UNSET, alias="RecommendedNumberOfCapacityUnitsToPurchase"
    )
    """The number of reserved capacity units that Amazon Web Services recommends that you purchase."""

    minimum_number_of_capacity_units_used_per_hour: Optional[str] = Field(
        default=UNSET, alias="MinimumNumberOfCapacityUnitsUsedPerHour"
    )
    """The minimum number of provisioned capacity units that you used in an hour during the historical period. Amazon
    Web Services uses this to calculate your recommended reservation purchases."""

    maximum_number_of_capacity_units_used_per_hour: Optional[str] = Field(
        default=UNSET, alias="MaximumNumberOfCapacityUnitsUsedPerHour"
    )
    """The maximum number of provisioned capacity units that you used in an hour during the historical period. Amazon
    Web Services uses this to calculate your recommended reservation purchases."""

    average_number_of_capacity_units_used_per_hour: Optional[str] = Field(
        default=UNSET, alias="AverageNumberOfCapacityUnitsUsedPerHour"
    )
    """The average number of provisioned capacity units that you used in an hour during the historical period. Amazon
    Web Services uses this to calculate your recommended reservation purchases."""


class ReservationPurchaseRecommendationDetailDict(TypedDict):
    account_id: NotRequired[str]
    instance_details: NotRequired[InstanceDetailsDict]
    recommended_number_of_instances_to_purchase: NotRequired[str]
    recommended_normalized_units_to_purchase: NotRequired[str]
    minimum_number_of_instances_used_per_hour: NotRequired[str]
    minimum_normalized_units_used_per_hour: NotRequired[str]
    maximum_number_of_instances_used_per_hour: NotRequired[str]
    maximum_normalized_units_used_per_hour: NotRequired[str]
    average_number_of_instances_used_per_hour: NotRequired[str]
    average_normalized_units_used_per_hour: NotRequired[str]
    average_utilization: NotRequired[str]
    estimated_break_even_in_months: NotRequired[str]
    currency_code: NotRequired[str]
    estimated_monthly_savings_amount: NotRequired[str]
    estimated_monthly_savings_percentage: NotRequired[str]
    estimated_monthly_on_demand_cost: NotRequired[str]
    estimated_reservation_cost_for_lookback_period: NotRequired[str]
    upfront_cost: NotRequired[str]
    recurring_standard_monthly_cost: NotRequired[str]
    reserved_capacity_details: NotRequired[ReservedCapacityDetailsDict]
    recommended_number_of_capacity_units_to_purchase: NotRequired[str]
    minimum_number_of_capacity_units_used_per_hour: NotRequired[str]
    maximum_number_of_capacity_units_used_per_hour: NotRequired[str]
    average_number_of_capacity_units_used_per_hour: NotRequired[str]
