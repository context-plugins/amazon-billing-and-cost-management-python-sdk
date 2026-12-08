from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .comparison_metric_value import ComparisonMetricValue, ComparisonMetricValueDict
from .cost_driver import CostDriver, CostDriverDict
from .expression import Expression, ExpressionDict


class CostComparisonDriver(SdkBaseModel):
    cost_selector: Optional[Expression] = Field(default=UNSET, alias="CostSelector")
    metrics: Optional[dict[str, ComparisonMetricValue]] = Field(default=UNSET, alias="Metrics")
    """A mapping of metric names to their comparison values."""

    cost_drivers: Optional[list[CostDriver]] = Field(default=UNSET, alias="CostDrivers")
    """An array of cost drivers, each representing a cost difference between the baseline and comparison time periods.
    Each entry also includes a metric delta (for example, usage change) that contributed to the cost variance, along
    with the identifier and type of change."""


class CostComparisonDriverDict(TypedDict):
    cost_selector: NotRequired[ExpressionDict]
    metrics: NotRequired[dict[str, ComparisonMetricValueDict]]
    cost_drivers: NotRequired[list[CostDriverDict]]
