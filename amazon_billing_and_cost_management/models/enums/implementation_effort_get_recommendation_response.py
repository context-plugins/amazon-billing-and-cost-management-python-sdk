from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImplementationEffortGetRecommendationResponse(str, Enum):
    """The effort required to implement the recommendation."""

    VERY_LOW = "VeryLow"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    VERY_HIGH = "VeryHigh"

    __str__ = str.__str__


ImplementationEffortGetRecommendationResponseOrStr: TypeAlias = Annotated[
    ImplementationEffortGetRecommendationResponse | str,
    open_enum_validator(ImplementationEffortGetRecommendationResponse),
]
