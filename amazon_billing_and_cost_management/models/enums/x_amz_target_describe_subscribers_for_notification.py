from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeSubscribersForNotification(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_SUBSCRIBERS_FOR_NOTIFICATION = "AWSBudgetServiceGateway.DescribeSubscribersForNotification"

    __str__ = str.__str__


XAmzTargetDescribeSubscribersForNotificationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeSubscribersForNotification | str,
    open_enum_validator(XAmzTargetDescribeSubscribersForNotification),
]
