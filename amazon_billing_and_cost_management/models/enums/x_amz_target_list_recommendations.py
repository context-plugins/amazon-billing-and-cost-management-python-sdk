from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRecommendations(str, Enum):
    COST_OPTIMIZATION_HUB_SERVICE_LIST_RECOMMENDATIONS = "CostOptimizationHubService.ListRecommendations"

    __str__ = str.__str__


XAmzTargetListRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetListRecommendations | str, open_enum_validator(XAmzTargetListRecommendations)
]
