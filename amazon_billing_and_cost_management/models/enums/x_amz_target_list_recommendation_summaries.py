from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRecommendationSummaries(str, Enum):
    COST_OPTIMIZATION_HUB_SERVICE_LIST_RECOMMENDATION_SUMMARIES = "CostOptimizationHubService.ListRecommendationSummaries"

    __str__ = str.__str__


XAmzTargetListRecommendationSummariesOrStr: TypeAlias = Annotated[
    XAmzTargetListRecommendationSummaries | str, open_enum_validator(XAmzTargetListRecommendationSummaries)
]
