from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .efficiency_metrics_by_group import EfficiencyMetricsByGroup, EfficiencyMetricsByGroupDict


class ListEfficiencyMetricsResponse(SdkBaseModel):
    efficiency_metrics_by_group: Optional[list[EfficiencyMetricsByGroup]] = Field(
        default=UNSET, alias="efficiencyMetricsByGroup"
    )
    """A list of cost efficiency metrics grouped by the specified dimension. Each group contains time-series data points
    with cost efficiency, potential savings, and optimzable spend for the specified time period."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next page of results. When this value is present in the response, additional groups are
    available. Pass this token in the nextToken parameter of a subsequent request to retrieve the next page."""


class ListEfficiencyMetricsResponseDict(TypedDict):
    efficiency_metrics_by_group: NotRequired[list[EfficiencyMetricsByGroupDict]]
    next_token: NotRequired[str]
