from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LookbackPeriodInDaysGetSavingsPlansPurchaseRecommendationRequest(str, Enum):
    """The lookback period that's used to generate the recommendation."""

    SEVEN_DAYS = "SEVEN_DAYS"
    THIRTY_DAYS = "THIRTY_DAYS"
    SIXTY_DAYS = "SIXTY_DAYS"

    __str__ = str.__str__


LookbackPeriodInDaysGetSavingsPlansPurchaseRecommendationRequestOrStr: TypeAlias = Annotated[
    LookbackPeriodInDaysGetSavingsPlansPurchaseRecommendationRequest | str,
    open_enum_validator(LookbackPeriodInDaysGetSavingsPlansPurchaseRecommendationRequest),
]
