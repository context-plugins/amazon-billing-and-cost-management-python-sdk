from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeBudgetNotificationsForAccount(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_NOTIFICATIONS_FOR_ACCOUNT = "AWSBudgetServiceGateway.DescribeBudgetNotificationsForAccount"

    __str__ = str.__str__


XAmzTargetDescribeBudgetNotificationsForAccountOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeBudgetNotificationsForAccount | str,
    open_enum_validator(XAmzTargetDescribeBudgetNotificationsForAccount),
]
