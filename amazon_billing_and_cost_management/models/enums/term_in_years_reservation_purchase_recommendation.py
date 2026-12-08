from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TermInYearsReservationPurchaseRecommendation(str, Enum):
    """The term of the reservation that you want recommendations for, in years."""

    ONE_YEAR = "ONE_YEAR"
    THREE_YEARS = "THREE_YEARS"

    __str__ = str.__str__


TermInYearsReservationPurchaseRecommendationOrStr: TypeAlias = Annotated[
    TermInYearsReservationPurchaseRecommendation | str,
    open_enum_validator(TermInYearsReservationPurchaseRecommendation),
]
