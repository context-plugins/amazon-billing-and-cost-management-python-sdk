from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExecuteBudgetAction(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_EXECUTE_BUDGET_ACTION = "AWSBudgetServiceGateway.ExecuteBudgetAction"

    __str__ = str.__str__


XAmzTargetExecuteBudgetActionOrStr: TypeAlias = Annotated[
    XAmzTargetExecuteBudgetAction | str, open_enum_validator(XAmzTargetExecuteBudgetAction)
]
