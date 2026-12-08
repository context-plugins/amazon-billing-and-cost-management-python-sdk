from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceRecommendationsApi(str, Enum):
    COST_OPTIMIZATION_HUB_SERVICE_GET_RECOMMENDATION = "CostOptimizationHubService.GetRecommendation"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceRecommendationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceRecommendationsApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceRecommendationsApi),
]
