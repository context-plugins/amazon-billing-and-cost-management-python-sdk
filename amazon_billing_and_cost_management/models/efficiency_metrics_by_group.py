from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metrics_by_time import MetricsByTime, MetricsByTimeDict


class EfficiencyMetricsByGroup(SdkBaseModel):
    metrics_by_time: Optional[list[MetricsByTime]] = Field(default=UNSET, alias="metricsByTime")
    """A list of time-series data points containing efficiency metrics for this group. Each data point includes an
    efficiency score, estimated savings, spending, and a timestamp corresponding to the specified granularity. This
    field is null when efficiency metrics cannot be calculated for the group, in which case the message field provides
    an explanation."""

    group: Optional[str] = UNSET
    """The value of the grouping dimension for this set of metrics. For example, if grouped by account ID, this field
    contains the account ID. If no grouping is specified, this field is empty."""

    message: Optional[str] = UNSET
    """An explanation of why efficiency metrics could not be calculated for this group when the metricsByTime field is
    null. Common reasons include insufficient or inconclusive cost and usage data during the specified time period. This
    field is null or empty when metrics are successfully calculated."""


class EfficiencyMetricsByGroupDict(TypedDict):
    metrics_by_time: NotRequired[list[MetricsByTimeDict]]
    group: NotRequired[str]
    message: NotRequired[str]
