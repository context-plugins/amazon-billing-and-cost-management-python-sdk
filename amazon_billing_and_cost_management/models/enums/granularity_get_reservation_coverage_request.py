from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GranularityGetReservationCoverageRequest(str, Enum):
    """The granularity of the Amazon Web Services cost data for the reservation. Valid values are MONTHLY and DAILY. If
    GroupBy is set, Granularity can't be set. If Granularity isn't set, the response object doesn't include Granularity,
    either MONTHLY or DAILY. The GetReservationCoverage operation supports only DAILY and MONTHLY granularities."""

    DAILY = "DAILY"
    MONTHLY = "MONTHLY"
    HOURLY = "HOURLY"

    __str__ = str.__str__


GranularityGetReservationCoverageRequestOrStr: TypeAlias = Annotated[
    GranularityGetReservationCoverageRequest | str, open_enum_validator(GranularityGetReservationCoverageRequest)
]
