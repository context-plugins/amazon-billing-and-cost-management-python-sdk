from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LookbackPeriodInDaysRightsizingRecommendationMetadata(str, Enum):
    """The number of days of previous usage that Amazon Web Services considers when making the recommendation."""

    SEVEN_DAYS = "SEVEN_DAYS"
    THIRTY_DAYS = "THIRTY_DAYS"
    SIXTY_DAYS = "SIXTY_DAYS"

    __str__ = str.__str__


LookbackPeriodInDaysRightsizingRecommendationMetadataOrStr: TypeAlias = Annotated[
    LookbackPeriodInDaysRightsizingRecommendationMetadata | str,
    open_enum_validator(LookbackPeriodInDaysRightsizingRecommendationMetadata),
]
