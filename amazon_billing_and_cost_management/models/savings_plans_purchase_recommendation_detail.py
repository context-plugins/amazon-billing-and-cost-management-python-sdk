from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .savings_plans_details import SavingsPlansDetails, SavingsPlansDetailsDict


class SavingsPlansPurchaseRecommendationDetail(SdkBaseModel):
    savings_plans_details: Optional[SavingsPlansDetails] = Field(default=UNSET, alias="SavingsPlansDetails")
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The AccountID the recommendation is generated for."""

    upfront_cost: Optional[str] = Field(default=UNSET, alias="UpfrontCost")
    """The upfront cost of the recommended Savings Plans, based on the selected payment option."""

    estimated_roi: Optional[str] = Field(default=UNSET, alias="EstimatedROI")
    """The estimated return on investment that's based on the recommended Savings Plans that you purchased. This is
    calculated as estimatedSavingsAmount/ estimatedSPCost*100."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency code that Amazon Web Services used to generate the recommendations and present potential savings."""

    estimated_sp_cost: Optional[str] = Field(default=UNSET, alias="EstimatedSPCost")
    """The cost of the recommended Savings Plans over the length of the lookback period."""

    estimated_on_demand_cost: Optional[str] = Field(default=UNSET, alias="EstimatedOnDemandCost")
    """The remaining On-Demand cost estimated to not be covered by the recommended Savings Plans, over the length of the
    lookback period."""

    estimated_on_demand_cost_with_current_commitment: Optional[str] = Field(
        default=UNSET, alias="EstimatedOnDemandCostWithCurrentCommitment"
    )
    """The estimated On-Demand costs you expect with no additional commitment, based on your usage of the selected time
    period and the Savings Plans you own."""

    estimated_savings_amount: Optional[str] = Field(default=UNSET, alias="EstimatedSavingsAmount")
    """The estimated savings amount that's based on the recommended Savings Plans over the length of the lookback
    period."""

    estimated_savings_percentage: Optional[str] = Field(default=UNSET, alias="EstimatedSavingsPercentage")
    """The estimated savings percentage relative to the total cost of applicable On-Demand usage over the lookback
    period."""

    hourly_commitment_to_purchase: Optional[str] = Field(default=UNSET, alias="HourlyCommitmentToPurchase")
    """The recommended hourly commitment level for the Savings Plans type and the configuration that's based on the
    usage during the lookback period."""

    estimated_average_utilization: Optional[str] = Field(default=UNSET, alias="EstimatedAverageUtilization")
    """The estimated utilization of the recommended Savings Plans."""

    estimated_monthly_savings_amount: Optional[str] = Field(default=UNSET, alias="EstimatedMonthlySavingsAmount")
    """The estimated monthly savings amount based on the recommended Savings Plans."""

    current_minimum_hourly_on_demand_spend: Optional[str] = Field(
        default=UNSET, alias="CurrentMinimumHourlyOnDemandSpend"
    )
    """The lowest value of hourly On-Demand spend over the lookback period of the applicable usage type."""

    current_maximum_hourly_on_demand_spend: Optional[str] = Field(
        default=UNSET, alias="CurrentMaximumHourlyOnDemandSpend"
    )
    """The highest value of hourly On-Demand spend over the lookback period of the applicable usage type."""

    current_average_hourly_on_demand_spend: Optional[str] = Field(
        default=UNSET, alias="CurrentAverageHourlyOnDemandSpend"
    )
    """The average value of hourly On-Demand spend over the lookback period of the applicable usage type."""

    recommendation_detail_id: Optional[str] = Field(default=UNSET, alias="RecommendationDetailId")
    """Contains detailed information about a specific Savings Plan recommendation."""


class SavingsPlansPurchaseRecommendationDetailDict(TypedDict):
    savings_plans_details: NotRequired[SavingsPlansDetailsDict]
    account_id: NotRequired[str]
    upfront_cost: NotRequired[str]
    estimated_roi: NotRequired[str]
    currency_code: NotRequired[str]
    estimated_sp_cost: NotRequired[str]
    estimated_on_demand_cost: NotRequired[str]
    estimated_on_demand_cost_with_current_commitment: NotRequired[str]
    estimated_savings_amount: NotRequired[str]
    estimated_savings_percentage: NotRequired[str]
    hourly_commitment_to_purchase: NotRequired[str]
    estimated_average_utilization: NotRequired[str]
    estimated_monthly_savings_amount: NotRequired[str]
    current_minimum_hourly_on_demand_spend: NotRequired[str]
    current_maximum_hourly_on_demand_spend: NotRequired[str]
    current_average_hourly_on_demand_spend: NotRequired[str]
    recommendation_detail_id: NotRequired[str]
