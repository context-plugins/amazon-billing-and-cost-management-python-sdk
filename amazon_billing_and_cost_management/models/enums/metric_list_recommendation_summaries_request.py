from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricListRecommendationSummariesRequest(str, Enum):
    SAVINGS_PERCENTAGE = "SavingsPercentage"

    __str__ = str.__str__


MetricListRecommendationSummariesRequestOrStr: TypeAlias = Annotated[
    MetricListRecommendationSummariesRequest | str, open_enum_validator(MetricListRecommendationSummariesRequest)
]
