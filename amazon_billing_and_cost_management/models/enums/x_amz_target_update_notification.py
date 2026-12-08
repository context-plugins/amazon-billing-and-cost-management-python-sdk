from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateNotification(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_UPDATE_NOTIFICATION = "AWSBudgetServiceGateway.UpdateNotification"

    __str__ = str.__str__


XAmzTargetUpdateNotificationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateNotification | str, open_enum_validator(XAmzTargetUpdateNotification)
]
