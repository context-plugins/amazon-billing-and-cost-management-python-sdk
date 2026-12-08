from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceBudgetsApi(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_CREATE_BUDGET = "AWSBudgetServiceGateway.CreateBudget"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceBudgetsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceBudgetsApi | str, open_enum_validator(XAmzTargetAwsCostExplorerServiceBudgetsApi)
]
