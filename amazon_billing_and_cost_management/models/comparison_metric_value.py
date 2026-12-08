from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ComparisonMetricValue(SdkBaseModel):
    baseline_time_period_amount: Optional[str] = Field(default=UNSET, alias="BaselineTimePeriodAmount")
    """The numeric value for the baseline time period measurement."""

    comparison_time_period_amount: Optional[str] = Field(default=UNSET, alias="ComparisonTimePeriodAmount")
    """The numeric value for the comparison time period measurement."""

    difference: Optional[str] = Field(default=UNSET, alias="Difference")
    """The calculated difference between ComparisonTimePeriodAmount and BaselineTimePeriodAmount."""

    unit: Optional[str] = Field(default=UNSET, alias="Unit")
    """The unit of measurement applicable to all numeric values in this comparison."""


class ComparisonMetricValueDict(TypedDict):
    baseline_time_period_amount: NotRequired[str]
    comparison_time_period_amount: NotRequired[str]
    difference: NotRequired[str]
    unit: NotRequired[str]
