from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TermInYearsSavingsPlansPurchaseRecommendation(str, Enum):
    """The Savings Plans recommendation term in years. It's used to generate the recommendation."""

    ONE_YEAR = "ONE_YEAR"
    THREE_YEARS = "THREE_YEARS"

    __str__ = str.__str__


TermInYearsSavingsPlansPurchaseRecommendationOrStr: TypeAlias = Annotated[
    TermInYearsSavingsPlansPurchaseRecommendation | str,
    open_enum_validator(TermInYearsSavingsPlansPurchaseRecommendation),
]
