from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LookbackPeriodInDaysReservationPurchaseRecommendation(str, Enum):
    """How many days of previous usage that Amazon Web Services considers when making this recommendation."""

    SEVEN_DAYS = "SEVEN_DAYS"
    THIRTY_DAYS = "THIRTY_DAYS"
    SIXTY_DAYS = "SIXTY_DAYS"

    __str__ = str.__str__


LookbackPeriodInDaysReservationPurchaseRecommendationOrStr: TypeAlias = Annotated[
    LookbackPeriodInDaysReservationPurchaseRecommendation | str,
    open_enum_validator(LookbackPeriodInDaysReservationPurchaseRecommendation),
]
