from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .comparison_metric_value import ComparisonMetricValue, ComparisonMetricValueDict
from .expression import Expression, ExpressionDict


class CostAndUsageComparison(SdkBaseModel):
    cost_and_usage_selector: Optional[Expression] = Field(default=UNSET, alias="CostAndUsageSelector")
    metrics: Optional[dict[str, ComparisonMetricValue]] = Field(default=UNSET, alias="Metrics")
    """A mapping of metric names to their comparison values."""


class CostAndUsageComparisonDict(TypedDict):
    cost_and_usage_selector: NotRequired[ExpressionDict]
    metrics: NotRequired[dict[str, ComparisonMetricValueDict]]
