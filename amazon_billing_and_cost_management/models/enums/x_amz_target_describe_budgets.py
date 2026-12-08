from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeBudgets(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGETS = "AWSBudgetServiceGateway.DescribeBudgets"

    __str__ = str.__str__


XAmzTargetDescribeBudgetsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeBudgets | str, open_enum_validator(XAmzTargetDescribeBudgets)
]
