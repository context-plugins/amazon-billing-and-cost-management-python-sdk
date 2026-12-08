from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateBudgetAction(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_UPDATE_BUDGET_ACTION = "AWSBudgetServiceGateway.UpdateBudgetAction"

    __str__ = str.__str__


XAmzTargetUpdateBudgetActionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateBudgetAction | str, open_enum_validator(XAmzTargetUpdateBudgetAction)
]
