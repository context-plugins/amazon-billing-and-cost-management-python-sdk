from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetReservationUtilization(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_RESERVATION_UTILIZATION = "AWSInsightsIndexService.GetReservationUtilization"

    __str__ = str.__str__


XAmzTargetGetReservationUtilizationOrStr: TypeAlias = Annotated[
    XAmzTargetGetReservationUtilization | str, open_enum_validator(XAmzTargetGetReservationUtilization)
]
