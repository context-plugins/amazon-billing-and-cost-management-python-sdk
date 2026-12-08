from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRightsizingRecommendation(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_RIGHTSIZING_RECOMMENDATION = "AWSInsightsIndexService.GetRightsizingRecommendation"

    __str__ = str.__str__


XAmzTargetGetRightsizingRecommendationOrStr: TypeAlias = Annotated[
    XAmzTargetGetRightsizingRecommendation | str, open_enum_validator(XAmzTargetGetRightsizingRecommendation)
]
