from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetUsageForecast(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_USAGE_FORECAST = "AWSInsightsIndexService.GetUsageForecast"

    __str__ = str.__str__


XAmzTargetGetUsageForecastOrStr: TypeAlias = Annotated[
    XAmzTargetGetUsageForecast | str, open_enum_validator(XAmzTargetGetUsageForecast)
]
