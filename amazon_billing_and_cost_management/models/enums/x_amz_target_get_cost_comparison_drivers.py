from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCostComparisonDrivers(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_COST_COMPARISON_DRIVERS = "AWSInsightsIndexService.GetCostComparisonDrivers"

    __str__ = str.__str__


XAmzTargetGetCostComparisonDriversOrStr: TypeAlias = Annotated[
    XAmzTargetGetCostComparisonDrivers | str, open_enum_validator(XAmzTargetGetCostComparisonDrivers)
]
