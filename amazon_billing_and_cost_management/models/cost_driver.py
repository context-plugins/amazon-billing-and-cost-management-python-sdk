from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .comparison_metric_value import ComparisonMetricValue, ComparisonMetricValueDict


class CostDriver(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The category or classification of the cost driver. Values include: BUNDLED_DISCOUNT, CREDIT, OUT_OF_CYCLE_CHARGE,
    REFUND, RECURRING_RESERVATION_FEE, RESERVATION_USAGE, RI_VOLUME_DISCOUNT, SAVINGS_PLAN_USAGE,
    SAVINGS_PLAN_RECURRING_FEE, SUPPORT_FEE, TAX, UPFRONT_RESERVATION_FEE, USAGE_CHANGE, COMMITMENT"""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The specific identifier of the cost driver."""

    metrics: Optional[dict[str, ComparisonMetricValue]] = Field(default=UNSET, alias="Metrics")
    """A mapping of metric names to their comparison values, measuring the impact of this cost driver."""


class CostDriverDict(TypedDict):
    type_: NotRequired[str]
    name: NotRequired[str]
    metrics: NotRequired[dict[str, ComparisonMetricValueDict]]
