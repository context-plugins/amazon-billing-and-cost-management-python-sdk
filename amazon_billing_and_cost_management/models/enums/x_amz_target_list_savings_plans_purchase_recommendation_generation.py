from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSavingsPlansPurchaseRecommendationGeneration(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_LIST_SAVINGS_PLANS_PURCHASE_RECOMMENDATION_GENERATION = "AWSInsightsIndexService.ListSavingsPlansPurchaseRecommendationGeneration"

    __str__ = str.__str__


XAmzTargetListSavingsPlansPurchaseRecommendationGenerationOrStr: TypeAlias = Annotated[
    XAmzTargetListSavingsPlansPurchaseRecommendationGeneration | str,
    open_enum_validator(XAmzTargetListSavingsPlansPurchaseRecommendationGeneration),
]
