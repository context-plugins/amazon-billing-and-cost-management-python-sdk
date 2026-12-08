from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GranularityGetReservationUtilizationRequest(str, Enum):
    """If GroupBy is set, Granularity can't be set. If Granularity isn't set, the response object doesn't include
    Granularity, either MONTHLY or DAILY. If both GroupBy and Granularity aren't set, GetReservationUtilization defaults
    to DAILY. The GetReservationUtilization operation supports only DAILY and MONTHLY granularities."""

    DAILY = "DAILY"
    MONTHLY = "MONTHLY"
    HOURLY = "HOURLY"

    __str__ = str.__str__


GranularityGetReservationUtilizationRequestOrStr: TypeAlias = Annotated[
    GranularityGetReservationUtilizationRequest | str, open_enum_validator(GranularityGetReservationUtilizationRequest)
]
