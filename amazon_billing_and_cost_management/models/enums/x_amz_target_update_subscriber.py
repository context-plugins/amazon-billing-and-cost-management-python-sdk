from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateSubscriber(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_UPDATE_SUBSCRIBER = "AWSBudgetServiceGateway.UpdateSubscriber"

    __str__ = str.__str__


XAmzTargetUpdateSubscriberOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateSubscriber | str, open_enum_validator(XAmzTargetUpdateSubscriber)
]
