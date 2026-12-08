from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LookbackPeriodInDaysAwsCostExplorerServiceRecommendationsApi(str, Enum):
    """The number of previous days that you want Amazon Web Services to consider when it calculates your
    recommendations."""

    SEVEN_DAYS = "SEVEN_DAYS"
    THIRTY_DAYS = "THIRTY_DAYS"
    SIXTY_DAYS = "SIXTY_DAYS"

    __str__ = str.__str__


LookbackPeriodInDaysAwsCostExplorerServiceRecommendationsApiOrStr: TypeAlias = Annotated[
    LookbackPeriodInDaysAwsCostExplorerServiceRecommendationsApi | str,
    open_enum_validator(LookbackPeriodInDaysAwsCostExplorerServiceRecommendationsApi),
]
