from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceSubscriberApi(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_CREATE_SUBSCRIBER = "AWSBudgetServiceGateway.CreateSubscriber"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceSubscriberApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceSubscriberApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceSubscriberApi),
]
