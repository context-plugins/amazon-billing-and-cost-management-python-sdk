from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceNotificationsApi(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_CREATE_NOTIFICATION = "AWSBudgetServiceGateway.CreateNotification"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceNotificationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceNotificationsApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceNotificationsApi),
]
