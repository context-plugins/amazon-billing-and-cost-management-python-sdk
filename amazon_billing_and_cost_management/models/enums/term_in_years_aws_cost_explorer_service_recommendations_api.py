from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TermInYearsAwsCostExplorerServiceRecommendationsApi(str, Enum):
    """The reservation term that you want recommendations for."""

    ONE_YEAR = "ONE_YEAR"
    THREE_YEARS = "THREE_YEARS"

    __str__ = str.__str__


TermInYearsAwsCostExplorerServiceRecommendationsApiOrStr: TypeAlias = Annotated[
    TermInYearsAwsCostExplorerServiceRecommendationsApi | str,
    open_enum_validator(TermInYearsAwsCostExplorerServiceRecommendationsApi),
]
