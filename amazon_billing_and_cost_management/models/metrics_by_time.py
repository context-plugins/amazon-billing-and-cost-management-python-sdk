from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricsByTime(SdkBaseModel):
    score: Optional[float] = UNSET
    """The efficiency score for this time period. The score represents a measure of how effectively the cloud resources
    are being optimized, with higher scores indicating better optimization performance."""

    savings: Optional[float] = UNSET
    """The estimated savings amount for this time period, representing the potential cost reduction achieved through
    optimization recommendations."""

    spend: Optional[float] = UNSET
    """The total spending amount for this time period."""

    timestamp: Optional[str] = UNSET
    """The timestamp for this data point. The format depends on the granularity: YYYY-MM-DD for daily metrics, or
    YYYY-MM for monthly metrics."""


class MetricsByTimeDict(TypedDict):
    score: NotRequired[float]
    savings: NotRequired[float]
    spend: NotRequired[float]
    timestamp: NotRequired[str]
