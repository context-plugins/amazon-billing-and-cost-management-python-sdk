from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeBudgetActionHistories(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_ACTION_HISTORIES = "AWSBudgetServiceGateway.DescribeBudgetActionHistories"

    __str__ = str.__str__


XAmzTargetDescribeBudgetActionHistoriesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeBudgetActionHistories | str, open_enum_validator(XAmzTargetDescribeBudgetActionHistories)
]
