from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommendation_detail_hourly_metrics import (
    RecommendationDetailHourlyMetrics,
    RecommendationDetailHourlyMetricsDict,
)


class SavingsPlansPurchaseAnalysisDetails(SdkBaseModel):
    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency code used for the analysis."""

    lookback_period_in_hours: Optional[str] = Field(default=UNSET, alias="LookbackPeriodInHours")
    """The lookback period in hours that's used to generate the analysis."""

    current_average_coverage: Optional[str] = Field(default=UNSET, alias="CurrentAverageCoverage")
    """The average value of hourly coverage over the lookback period."""

    current_average_hourly_on_demand_spend: Optional[str] = Field(
        default=UNSET, alias="CurrentAverageHourlyOnDemandSpend"
    )
    """The average value of hourly On-Demand spend over the lookback period."""

    current_maximum_hourly_on_demand_spend: Optional[str] = Field(
        default=UNSET, alias="CurrentMaximumHourlyOnDemandSpend"
    )
    """The highest value of hourly On-Demand spend over the lookback period."""

    current_minimum_hourly_on_demand_spend: Optional[str] = Field(
        default=UNSET, alias="CurrentMinimumHourlyOnDemandSpend"
    )
    """The lowest value of hourly On-Demand spend over the lookback period."""

    current_on_demand_spend: Optional[str] = Field(default=UNSET, alias="CurrentOnDemandSpend")
    """The current total On-Demand spend over the lookback period."""

    existing_hourly_commitment: Optional[str] = Field(default=UNSET, alias="ExistingHourlyCommitment")
    """The existing hourly commitment for the Savings Plan type."""

    hourly_commitment_to_purchase: Optional[str] = Field(default=UNSET, alias="HourlyCommitmentToPurchase")
    """The recommended or custom hourly commitment."""

    estimated_average_coverage: Optional[str] = Field(default=UNSET, alias="EstimatedAverageCoverage")
    """The estimated coverage of the Savings Plan."""

    estimated_average_utilization: Optional[str] = Field(default=UNSET, alias="EstimatedAverageUtilization")
    """The estimated utilization of the Savings Plan."""

    estimated_monthly_savings_amount: Optional[str] = Field(default=UNSET, alias="EstimatedMonthlySavingsAmount")
    """The estimated monthly savings amount based on the Savings Plan."""

    estimated_on_demand_cost: Optional[str] = Field(default=UNSET, alias="EstimatedOnDemandCost")
    """The remaining On-Demand cost estimated to not be covered by the Savings Plan over the length of the lookback
    period."""

    estimated_on_demand_cost_with_current_commitment: Optional[str] = Field(
        default=UNSET, alias="EstimatedOnDemandCostWithCurrentCommitment"
    )
    """The estimated On-Demand cost you expect with no additional commitment based on your usage of the selected time
    period and the Savings Plan you own."""

    estimated_roi: Optional[str] = Field(default=UNSET, alias="EstimatedROI")
    """The estimated return on investment that's based on the Savings Plan and estimated savings. This is calculated as
    estimatedSavingsAmount/estimatedSPCost*100."""

    estimated_savings_amount: Optional[str] = Field(default=UNSET, alias="EstimatedSavingsAmount")
    """The estimated savings amount that's based on the Savings Plan over the length of the lookback period."""

    estimated_savings_percentage: Optional[str] = Field(default=UNSET, alias="EstimatedSavingsPercentage")
    """The estimated savings percentage relative to the total cost over the cost calculation lookback period."""

    estimated_commitment_cost: Optional[str] = Field(default=UNSET, alias="EstimatedCommitmentCost")
    """The estimated cost of the Savings Plan over the length of the lookback period."""

    latest_usage_timestamp: Optional[str] = Field(default=UNSET, alias="LatestUsageTimestamp")
    """The date and time of the last hour that went into the analysis."""

    upfront_cost: Optional[str] = Field(default=UNSET, alias="UpfrontCost")
    """The upfront cost of the Savings Plan based on the selected payment option."""

    additional_metadata: Optional[str] = Field(default=UNSET, alias="AdditionalMetadata")
    """Additional metadata that might be applicable to the commitment."""

    metrics_over_lookback_period: Optional[list[RecommendationDetailHourlyMetrics]] = Field(
        default=UNSET, alias="MetricsOverLookbackPeriod"
    )
    """The related hourly cost, coverage, and utilization metrics over the lookback period."""


class SavingsPlansPurchaseAnalysisDetailsDict(TypedDict):
    currency_code: NotRequired[str]
    lookback_period_in_hours: NotRequired[str]
    current_average_coverage: NotRequired[str]
    current_average_hourly_on_demand_spend: NotRequired[str]
    current_maximum_hourly_on_demand_spend: NotRequired[str]
    current_minimum_hourly_on_demand_spend: NotRequired[str]
    current_on_demand_spend: NotRequired[str]
    existing_hourly_commitment: NotRequired[str]
    hourly_commitment_to_purchase: NotRequired[str]
    estimated_average_coverage: NotRequired[str]
    estimated_average_utilization: NotRequired[str]
    estimated_monthly_savings_amount: NotRequired[str]
    estimated_on_demand_cost: NotRequired[str]
    estimated_on_demand_cost_with_current_commitment: NotRequired[str]
    estimated_roi: NotRequired[str]
    estimated_savings_amount: NotRequired[str]
    estimated_savings_percentage: NotRequired[str]
    estimated_commitment_cost: NotRequired[str]
    latest_usage_timestamp: NotRequired[str]
    upfront_cost: NotRequired[str]
    additional_metadata: NotRequired[str]
    metrics_over_lookback_period: NotRequired[list[RecommendationDetailHourlyMetricsDict]]
