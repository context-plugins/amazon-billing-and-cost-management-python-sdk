from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .forecast_result import ForecastResult, ForecastResultDict
from .metric_value import MetricValue, MetricValueDict


class GetUsageForecastResponse(SdkBaseModel):
    total: Optional[MetricValue] = Field(default=UNSET, alias="Total")
    forecast_results_by_time: Optional[list[ForecastResult]] = Field(default=UNSET, alias="ForecastResultsByTime")
    """The forecasts for your query, in order. For DAILY forecasts, this is a list of days. For MONTHLY forecasts, this
    is a list of months."""


class GetUsageForecastResponseDict(TypedDict):
    total: NotRequired[MetricValueDict]
    forecast_results_by_time: NotRequired[list[ForecastResultDict]]
