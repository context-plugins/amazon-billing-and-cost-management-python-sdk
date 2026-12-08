from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetReservationCoverage(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_RESERVATION_COVERAGE = "AWSInsightsIndexService.GetReservationCoverage"

    __str__ = str.__str__


XAmzTargetGetReservationCoverageOrStr: TypeAlias = Annotated[
    XAmzTargetGetReservationCoverage | str, open_enum_validator(XAmzTargetGetReservationCoverage)
]
