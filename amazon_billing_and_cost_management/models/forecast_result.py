from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict


class ForecastResult(SdkBaseModel):
    time_period: Optional[DateInterval] = Field(default=UNSET, alias="TimePeriod")
    mean_value: Optional[str] = Field(default=UNSET, alias="MeanValue")
    """The mean value of the forecast."""

    prediction_interval_lower_bound: Optional[str] = Field(default=UNSET, alias="PredictionIntervalLowerBound")
    """The lower limit for the prediction interval."""

    prediction_interval_upper_bound: Optional[str] = Field(default=UNSET, alias="PredictionIntervalUpperBound")
    """The upper limit for the prediction interval."""


class ForecastResultDict(TypedDict):
    time_period: NotRequired[DateIntervalDict]
    mean_value: NotRequired[str]
    prediction_interval_lower_bound: NotRequired[str]
    prediction_interval_upper_bound: NotRequired[str]
