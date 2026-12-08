from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeNotificationsForBudget(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_NOTIFICATIONS_FOR_BUDGET = "AWSBudgetServiceGateway.DescribeNotificationsForBudget"

    __str__ = str.__str__


XAmzTargetDescribeNotificationsForBudgetOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeNotificationsForBudget | str, open_enum_validator(XAmzTargetDescribeNotificationsForBudget)
]
