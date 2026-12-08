from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeBudgetActionsForBudget(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_ACTIONS_FOR_BUDGET = "AWSBudgetServiceGateway.DescribeBudgetActionsForBudget"

    __str__ = str.__str__


XAmzTargetDescribeBudgetActionsForBudgetOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeBudgetActionsForBudget | str, open_enum_validator(XAmzTargetDescribeBudgetActionsForBudget)
]
