from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeBudgetPerformanceHistory(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_PERFORMANCE_HISTORY = "AWSBudgetServiceGateway.DescribeBudgetPerformanceHistory"

    __str__ = str.__str__


XAmzTargetDescribeBudgetPerformanceHistoryOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeBudgetPerformanceHistory | str, open_enum_validator(XAmzTargetDescribeBudgetPerformanceHistory)
]
