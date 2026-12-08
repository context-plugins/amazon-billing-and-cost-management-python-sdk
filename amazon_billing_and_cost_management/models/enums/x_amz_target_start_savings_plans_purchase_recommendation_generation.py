from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartSavingsPlansPurchaseRecommendationGeneration(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_START_SAVINGS_PLANS_PURCHASE_RECOMMENDATION_GENERATION = "AWSInsightsIndexService.StartSavingsPlansPurchaseRecommendationGeneration"

    __str__ = str.__str__


XAmzTargetStartSavingsPlansPurchaseRecommendationGenerationOrStr: TypeAlias = Annotated[
    XAmzTargetStartSavingsPlansPurchaseRecommendationGeneration | str,
    open_enum_validator(XAmzTargetStartSavingsPlansPurchaseRecommendationGeneration),
]
