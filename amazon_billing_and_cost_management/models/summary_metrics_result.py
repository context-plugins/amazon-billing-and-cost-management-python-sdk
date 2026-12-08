from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SummaryMetricsResult(SdkBaseModel):
    savings_percentage: Optional[str] = Field(default=UNSET, alias="savingsPercentage")
    """The savings percentage based on your Amazon Web Services spend over the past 30 days. Savings percentage is only
    supported when filtering by Region, account ID, or tags."""


class SummaryMetricsResultDict(TypedDict):
    savings_percentage: NotRequired[str]
