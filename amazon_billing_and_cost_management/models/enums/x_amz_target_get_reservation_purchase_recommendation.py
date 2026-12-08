from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetReservationPurchaseRecommendation(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_RESERVATION_PURCHASE_RECOMMENDATION = "AWSInsightsIndexService.GetReservationPurchaseRecommendation"

    __str__ = str.__str__


XAmzTargetGetReservationPurchaseRecommendationOrStr: TypeAlias = Annotated[
    XAmzTargetGetReservationPurchaseRecommendation | str,
    open_enum_validator(XAmzTargetGetReservationPurchaseRecommendation),
]
