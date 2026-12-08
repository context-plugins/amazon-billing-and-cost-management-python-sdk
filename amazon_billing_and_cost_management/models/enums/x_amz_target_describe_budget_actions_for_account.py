from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeBudgetActionsForAccount(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_ACTIONS_FOR_ACCOUNT = "AWSBudgetServiceGateway.DescribeBudgetActionsForAccount"

    __str__ = str.__str__


XAmzTargetDescribeBudgetActionsForAccountOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeBudgetActionsForAccount | str, open_enum_validator(XAmzTargetDescribeBudgetActionsForAccount)
]
