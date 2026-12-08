from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSavingsPlanPurchaseRecommendationDetails(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_SAVINGS_PLAN_PURCHASE_RECOMMENDATION_DETAILS = "AWSInsightsIndexService.GetSavingsPlanPurchaseRecommendationDetails"

    __str__ = str.__str__


XAmzTargetGetSavingsPlanPurchaseRecommendationDetailsOrStr: TypeAlias = Annotated[
    XAmzTargetGetSavingsPlanPurchaseRecommendationDetails | str,
    open_enum_validator(XAmzTargetGetSavingsPlanPurchaseRecommendationDetails),
]
