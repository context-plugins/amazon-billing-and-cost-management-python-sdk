from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TermInYearsGetSavingsPlansPurchaseRecommendationRequest(str, Enum):
    """The savings plan recommendation term that's used to generate these recommendations."""

    ONE_YEAR = "ONE_YEAR"
    THREE_YEARS = "THREE_YEARS"

    __str__ = str.__str__


TermInYearsGetSavingsPlansPurchaseRecommendationRequestOrStr: TypeAlias = Annotated[
    TermInYearsGetSavingsPlansPurchaseRecommendationRequest | str,
    open_enum_validator(TermInYearsGetSavingsPlansPurchaseRecommendationRequest),
]
