from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GranularityGetSavingsPlansCoverageRequest(str, Enum):
    """The granularity of the Amazon Web Services cost data for your Savings Plans. Granularity can't be set if GroupBy
    is set. The GetSavingsPlansCoverage operation supports only DAILY and MONTHLY granularities."""

    DAILY = "DAILY"
    MONTHLY = "MONTHLY"
    HOURLY = "HOURLY"

    __str__ = str.__str__


GranularityGetSavingsPlansCoverageRequestOrStr: TypeAlias = Annotated[
    GranularityGetSavingsPlansCoverageRequest | str, open_enum_validator(GranularityGetSavingsPlansCoverageRequest)
]
