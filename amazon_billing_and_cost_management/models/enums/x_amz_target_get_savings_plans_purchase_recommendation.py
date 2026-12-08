from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSavingsPlansPurchaseRecommendation(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_SAVINGS_PLANS_PURCHASE_RECOMMENDATION = "AWSInsightsIndexService.GetSavingsPlansPurchaseRecommendation"

    __str__ = str.__str__


XAmzTargetGetSavingsPlansPurchaseRecommendationOrStr: TypeAlias = Annotated[
    XAmzTargetGetSavingsPlansPurchaseRecommendation | str,
    open_enum_validator(XAmzTargetGetSavingsPlansPurchaseRecommendation),
]
