from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SavingsPlansPurchaseRecommendationSummary(SdkBaseModel):
    estimated_roi: Optional[str] = Field(default=UNSET, alias="EstimatedROI")
    """The estimated return on investment that's based on the recommended Savings Plans and estimated savings."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency code that Amazon Web Services used to generate the recommendations and present potential savings."""

    estimated_total_cost: Optional[str] = Field(default=UNSET, alias="EstimatedTotalCost")
    """The estimated total cost of the usage after purchasing the recommended Savings Plans. This is a sum of the cost
    of Savings Plans during this term, and the remaining On-Demand usage."""

    current_on_demand_spend: Optional[str] = Field(default=UNSET, alias="CurrentOnDemandSpend")
    """The current total on demand spend of the applicable usage types over the lookback period."""

    estimated_savings_amount: Optional[str] = Field(default=UNSET, alias="EstimatedSavingsAmount")
    """The estimated total savings over the lookback period, based on the purchase of the recommended Savings Plans."""

    total_recommendation_count: Optional[str] = Field(default=UNSET, alias="TotalRecommendationCount")
    """The aggregate number of Savings Plans recommendations that exist for your account."""

    daily_commitment_to_purchase: Optional[str] = Field(default=UNSET, alias="DailyCommitmentToPurchase")
    """The recommended Savings Plans cost on a daily (24 hourly) basis."""

    hourly_commitment_to_purchase: Optional[str] = Field(default=UNSET, alias="HourlyCommitmentToPurchase")
    """The recommended hourly commitment that's based on the recommendation parameters."""

    estimated_savings_percentage: Optional[str] = Field(default=UNSET, alias="EstimatedSavingsPercentage")
    """The estimated savings relative to the total cost of On-Demand usage, over the lookback period. This is calculated
    as estimatedSavingsAmount/ CurrentOnDemandSpend*100."""

    estimated_monthly_savings_amount: Optional[str] = Field(default=UNSET, alias="EstimatedMonthlySavingsAmount")
    """The estimated monthly savings amount that's based on the recommended Savings Plans purchase."""

    estimated_on_demand_cost_with_current_commitment: Optional[str] = Field(
        default=UNSET, alias="EstimatedOnDemandCostWithCurrentCommitment"
    )
    """The estimated On-Demand costs you expect with no additional commitment. It's based on your usage of the selected
    time period and the Savings Plans you own."""


class SavingsPlansPurchaseRecommendationSummaryDict(TypedDict):
    estimated_roi: NotRequired[str]
    currency_code: NotRequired[str]
    estimated_total_cost: NotRequired[str]
    current_on_demand_spend: NotRequired[str]
    estimated_savings_amount: NotRequired[str]
    total_recommendation_count: NotRequired[str]
    daily_commitment_to_purchase: NotRequired[str]
    hourly_commitment_to_purchase: NotRequired[str]
    estimated_savings_percentage: NotRequired[str]
    estimated_monthly_savings_amount: NotRequired[str]
    estimated_on_demand_cost_with_current_commitment: NotRequired[str]
