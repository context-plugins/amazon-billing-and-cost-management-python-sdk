from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TermInYearsRecommendationDetailData(str, Enum):
    """The term of the commitment in years."""

    ONE_YEAR = "ONE_YEAR"
    THREE_YEARS = "THREE_YEARS"

    __str__ = str.__str__


TermInYearsRecommendationDetailDataOrStr: TypeAlias = Annotated[
    TermInYearsRecommendationDetailData | str, open_enum_validator(TermInYearsRecommendationDetailData)
]
