from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteBudgetAction(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_DELETE_BUDGET_ACTION = "AWSBudgetServiceGateway.DeleteBudgetAction"

    __str__ = str.__str__


XAmzTargetDeleteBudgetActionOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteBudgetAction | str, open_enum_validator(XAmzTargetDeleteBudgetAction)
]
