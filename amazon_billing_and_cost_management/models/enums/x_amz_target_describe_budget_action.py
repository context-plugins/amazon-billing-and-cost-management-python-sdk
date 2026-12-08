from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeBudgetAction(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_ACTION = "AWSBudgetServiceGateway.DescribeBudgetAction"

    __str__ = str.__str__


XAmzTargetDescribeBudgetActionOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeBudgetAction | str, open_enum_validator(XAmzTargetDescribeBudgetAction)
]
