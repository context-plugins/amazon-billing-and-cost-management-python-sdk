from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteSubscriber(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_DELETE_SUBSCRIBER = "AWSBudgetServiceGateway.DeleteSubscriber"

    __str__ = str.__str__


XAmzTargetDeleteSubscriberOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteSubscriber | str, open_enum_validator(XAmzTargetDeleteSubscriber)
]
