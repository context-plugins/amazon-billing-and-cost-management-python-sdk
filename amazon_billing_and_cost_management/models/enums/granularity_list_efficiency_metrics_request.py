from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GranularityListEfficiencyMetricsRequest(str, Enum):
    """The time granularity for the cost efficiency metrics. Specify Daily for metrics aggregated by day, or Monthly for
    metrics aggregated by month."""

    DAILY = "Daily"
    MONTHLY = "Monthly"

    __str__ = str.__str__


GranularityListEfficiencyMetricsRequestOrStr: TypeAlias = Annotated[
    GranularityListEfficiencyMetricsRequest | str, open_enum_validator(GranularityListEfficiencyMetricsRequest)
]
