from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceForecastingApi(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_COST_FORECAST = "AWSInsightsIndexService.GetCostForecast"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceForecastingApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceForecastingApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceForecastingApi),
]
