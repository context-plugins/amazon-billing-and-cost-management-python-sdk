from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeBudget(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET = "AWSBudgetServiceGateway.DescribeBudget"

    __str__ = str.__str__


XAmzTargetDescribeBudgetOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeBudget | str, open_enum_validator(XAmzTargetDescribeBudget)
]
