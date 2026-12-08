from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteNotification(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_DELETE_NOTIFICATION = "AWSBudgetServiceGateway.DeleteNotification"

    __str__ = str.__str__


XAmzTargetDeleteNotificationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteNotification | str, open_enum_validator(XAmzTargetDeleteNotification)
]
