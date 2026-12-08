from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TerminateRecommendationDetail(SdkBaseModel):
    estimated_monthly_savings: Optional[str] = Field(default=UNSET, alias="EstimatedMonthlySavings")
    """The estimated savings that result from modification, on a monthly basis."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency code that Amazon Web Services used to calculate the costs for this instance."""


class TerminateRecommendationDetailDict(TypedDict):
    estimated_monthly_savings: NotRequired[str]
    currency_code: NotRequired[str]
