from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RightsizingRecommendationSummary(SdkBaseModel):
    total_recommendation_count: Optional[str] = Field(default=UNSET, alias="TotalRecommendationCount")
    """The total number of instance recommendations."""

    estimated_total_monthly_savings_amount: Optional[str] = Field(
        default=UNSET, alias="EstimatedTotalMonthlySavingsAmount"
    )
    """The estimated total savings resulting from modifications, on a monthly basis."""

    savings_currency_code: Optional[str] = Field(default=UNSET, alias="SavingsCurrencyCode")
    """The currency code that Amazon Web Services used to calculate the savings."""

    savings_percentage: Optional[str] = Field(default=UNSET, alias="SavingsPercentage")
    """The savings percentage based on the recommended modifications. It's relative to the total On-Demand costs that
    are associated with these instances."""


class RightsizingRecommendationSummaryDict(TypedDict):
    total_recommendation_count: NotRequired[str]
    estimated_total_monthly_savings_amount: NotRequired[str]
    savings_currency_code: NotRequired[str]
    savings_percentage: NotRequired[str]
