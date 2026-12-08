from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .enums.granularity_aws_cost_explorer_service_forecasting_api import (
    GranularityAwsCostExplorerServiceForecastingApiOrStr,
)
from .enums.metric_aws_cost_explorer_service_forecasting_api import MetricAwsCostExplorerServiceForecastingApiOrStr
from .expression import Expression, ExpressionDict


class GetCostForecastRequest(SdkBaseModel):
    time_period: DateInterval = Field(alias="TimePeriod")
    metric: MetricAwsCostExplorerServiceForecastingApiOrStr = Field(alias="Metric")
    """Which metric Cost Explorer uses to create your forecast. For more information about blended and unblended rates,
    see Why does the "blended" annotation appear on some line items in my bill?. Valid values for a GetCostForecast call
    are the following: AMORTIZED_COST BLENDED_COST NET_AMORTIZED_COST NET_UNBLENDED_COST UNBLENDED_COST"""

    granularity: GranularityAwsCostExplorerServiceForecastingApiOrStr = Field(alias="Granularity")
    """How granular you want the forecast to be. You can get 3 months of DAILY forecasts or 18 months of MONTHLY
    forecasts. The GetCostForecast operation supports only DAILY and MONTHLY granularities."""

    filter: Optional[Expression] = Field(default=UNSET, alias="Filter")
    billing_view_arn: Optional[str] = Field(default=UNSET, alias="BillingViewArn")
    """The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which
    particular billing view you want to interact with or retrieve information from when making API calls related to
    Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the
    ListBillingViews API."""

    prediction_interval_level: Optional[int] = Field(default=UNSET, alias="PredictionIntervalLevel")
    """Cost Explorer always returns the mean forecast as a single point. You can request a prediction interval around
    the mean by specifying a confidence level. The higher the confidence level, the more confident Cost Explorer is
    about the actual value falling in the prediction interval. Higher confidence levels result in wider prediction
    intervals."""


class GetCostForecastRequestDict(TypedDict):
    time_period: DateIntervalDict
    metric: MetricAwsCostExplorerServiceForecastingApiOrStr
    granularity: GranularityAwsCostExplorerServiceForecastingApiOrStr
    filter: NotRequired[ExpressionDict]
    billing_view_arn: NotRequired[str]
    prediction_interval_level: NotRequired[int]
