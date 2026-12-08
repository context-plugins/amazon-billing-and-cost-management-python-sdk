from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.account_scope_recommendation_detail_data import AccountScopeRecommendationDetailDataOrStr
from .enums.lookback_period_in_days import LookbackPeriodInDaysOrStr
from .enums.payment_option_recommendation_detail_data import PaymentOptionRecommendationDetailDataOrStr
from .enums.savings_plans_type_recommendation_detail_data import SavingsPlansTypeRecommendationDetailDataOrStr
from .enums.term_in_years_recommendation_detail_data import TermInYearsRecommendationDetailDataOrStr
from .recommendation_detail_hourly_metrics import (
    RecommendationDetailHourlyMetrics,
    RecommendationDetailHourlyMetricsDict,
)


class RecommendationDetailData(SdkBaseModel):
    account_scope: Optional[AccountScopeRecommendationDetailDataOrStr] = Field(default=UNSET, alias="AccountScope")
    """The account scope that you want your recommendations for. Amazon Web Services calculates recommendations
    including the management account and member accounts if the value is set to PAYER. If the value is LINKED,
    recommendations are calculated for individual member accounts only."""

    lookback_period_in_days: Optional[LookbackPeriodInDaysOrStr] = Field(default=UNSET, alias="LookbackPeriodInDays")
    """How many days of previous usage that Amazon Web Services considers when making this recommendation."""

    savings_plans_type: Optional[SavingsPlansTypeRecommendationDetailDataOrStr] = Field(
        default=UNSET, alias="SavingsPlansType"
    )
    """The requested Savings Plan recommendation type."""

    term_in_years: Optional[TermInYearsRecommendationDetailDataOrStr] = Field(default=UNSET, alias="TermInYears")
    """The term of the commitment in years."""

    payment_option: Optional[PaymentOptionRecommendationDetailDataOrStr] = Field(default=UNSET, alias="PaymentOption")
    """The payment option for the commitment (for example, All Upfront or No Upfront)."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The AccountID that the recommendation is generated for."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency code that Amazon Web Services used to generate the recommendation and present potential savings."""

    instance_family: Optional[str] = Field(default=UNSET, alias="InstanceFamily")
    """The instance family of the recommended Savings Plan."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The region the recommendation is generated for."""

    offering_id: Optional[str] = Field(default=UNSET, alias="OfferingId")
    """The unique ID that's used to distinguish Savings Plans from one another."""

    generation_timestamp: Optional[str] = Field(default=UNSET, alias="GenerationTimestamp")
    latest_usage_timestamp: Optional[str] = Field(default=UNSET, alias="LatestUsageTimestamp")
    current_average_hourly_on_demand_spend: Optional[str] = Field(
        default=UNSET, alias="CurrentAverageHourlyOnDemandSpend"
    )
    """The average value of hourly On-Demand spend over the lookback period of the applicable usage type."""

    current_maximum_hourly_on_demand_spend: Optional[str] = Field(
        default=UNSET, alias="CurrentMaximumHourlyOnDemandSpend"
    )
    """The highest value of hourly On-Demand spend over the lookback period of the applicable usage type."""

    current_minimum_hourly_on_demand_spend: Optional[str] = Field(
        default=UNSET, alias="CurrentMinimumHourlyOnDemandSpend"
    )
    """The lowest value of hourly On-Demand spend over the lookback period of the applicable usage type."""

    estimated_average_utilization: Optional[str] = Field(default=UNSET, alias="EstimatedAverageUtilization")
    """The estimated utilization of the recommended Savings Plan."""

    estimated_monthly_savings_amount: Optional[str] = Field(default=UNSET, alias="EstimatedMonthlySavingsAmount")
    """The estimated monthly savings amount based on the recommended Savings Plan."""

    estimated_on_demand_cost: Optional[str] = Field(default=UNSET, alias="EstimatedOnDemandCost")
    """The remaining On-Demand cost estimated to not be covered by the recommended Savings Plan, over the length of the
    lookback period."""

    estimated_on_demand_cost_with_current_commitment: Optional[str] = Field(
        default=UNSET, alias="EstimatedOnDemandCostWithCurrentCommitment"
    )
    """The estimated On-Demand costs you expect with no additional commitment, based on your usage of the selected time
    period and the Savings Plan you own."""

    estimated_roi: Optional[str] = Field(default=UNSET, alias="EstimatedROI")
    """The estimated return on investment that's based on the recommended Savings Plan that you purchased. This is
    calculated as estimatedSavingsAmount/estimatedSPCost*100."""

    estimated_sp_cost: Optional[str] = Field(default=UNSET, alias="EstimatedSPCost")
    """The cost of the recommended Savings Plan over the length of the lookback period."""

    estimated_savings_amount: Optional[str] = Field(default=UNSET, alias="EstimatedSavingsAmount")
    """The estimated savings amount that's based on the recommended Savings Plan over the length of the lookback
    period."""

    estimated_savings_percentage: Optional[str] = Field(default=UNSET, alias="EstimatedSavingsPercentage")
    """The estimated savings percentage relative to the total cost of applicable On-Demand usage over the lookback
    period."""

    existing_hourly_commitment: Optional[str] = Field(default=UNSET, alias="ExistingHourlyCommitment")
    """The existing hourly commitment for the Savings Plan type."""

    hourly_commitment_to_purchase: Optional[str] = Field(default=UNSET, alias="HourlyCommitmentToPurchase")
    """The recommended hourly commitment level for the Savings Plan type and the configuration that's based on the usage
    during the lookback period."""

    upfront_cost: Optional[str] = Field(default=UNSET, alias="UpfrontCost")
    """The upfront cost of the recommended Savings Plan, based on the selected payment option."""

    current_average_coverage: Optional[str] = Field(default=UNSET, alias="CurrentAverageCoverage")
    """The average value of hourly coverage over the lookback period."""

    estimated_average_coverage: Optional[str] = Field(default=UNSET, alias="EstimatedAverageCoverage")
    """The estimated coverage of the recommended Savings Plan."""

    metrics_over_lookback_period: Optional[list[RecommendationDetailHourlyMetrics]] = Field(
        default=UNSET, alias="MetricsOverLookbackPeriod"
    )
    """The related hourly cost, coverage, and utilization metrics over the lookback period."""


class RecommendationDetailDataDict(TypedDict):
    account_scope: NotRequired[AccountScopeRecommendationDetailDataOrStr]
    lookback_period_in_days: NotRequired[LookbackPeriodInDaysOrStr]
    savings_plans_type: NotRequired[SavingsPlansTypeRecommendationDetailDataOrStr]
    term_in_years: NotRequired[TermInYearsRecommendationDetailDataOrStr]
    payment_option: NotRequired[PaymentOptionRecommendationDetailDataOrStr]
    account_id: NotRequired[str]
    currency_code: NotRequired[str]
    instance_family: NotRequired[str]
    region: NotRequired[str]
    offering_id: NotRequired[str]
    generation_timestamp: NotRequired[str]
    latest_usage_timestamp: NotRequired[str]
    current_average_hourly_on_demand_spend: NotRequired[str]
    current_maximum_hourly_on_demand_spend: NotRequired[str]
    current_minimum_hourly_on_demand_spend: NotRequired[str]
    estimated_average_utilization: NotRequired[str]
    estimated_monthly_savings_amount: NotRequired[str]
    estimated_on_demand_cost: NotRequired[str]
    estimated_on_demand_cost_with_current_commitment: NotRequired[str]
    estimated_roi: NotRequired[str]
    estimated_sp_cost: NotRequired[str]
    estimated_savings_amount: NotRequired[str]
    estimated_savings_percentage: NotRequired[str]
    existing_hourly_commitment: NotRequired[str]
    hourly_commitment_to_purchase: NotRequired[str]
    upfront_cost: NotRequired[str]
    current_average_coverage: NotRequired[str]
    estimated_average_coverage: NotRequired[str]
    metrics_over_lookback_period: NotRequired[list[RecommendationDetailHourlyMetricsDict]]
