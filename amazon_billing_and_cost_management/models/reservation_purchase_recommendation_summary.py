from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReservationPurchaseRecommendationSummary(SdkBaseModel):
    total_estimated_monthly_savings_amount: Optional[str] = Field(
        default=UNSET, alias="TotalEstimatedMonthlySavingsAmount"
    )
    """The total amount that Amazon Web Services estimates that this recommendation could save you in a month."""

    total_estimated_monthly_savings_percentage: Optional[str] = Field(
        default=UNSET, alias="TotalEstimatedMonthlySavingsPercentage"
    )
    """The total amount that Amazon Web Services estimates that this recommendation could save you in a month, as a
    percentage of your costs."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency code used for this recommendation."""


class ReservationPurchaseRecommendationSummaryDict(TypedDict):
    total_estimated_monthly_savings_amount: NotRequired[str]
    total_estimated_monthly_savings_percentage: NotRequired[str]
    currency_code: NotRequired[str]
