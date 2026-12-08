from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteBudget(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_DELETE_BUDGET = "AWSBudgetServiceGateway.DeleteBudget"

    __str__ = str.__str__


XAmzTargetDeleteBudgetOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteBudget | str, open_enum_validator(XAmzTargetDeleteBudget)
]
