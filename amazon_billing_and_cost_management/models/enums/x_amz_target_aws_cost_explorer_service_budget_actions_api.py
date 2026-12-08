from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceBudgetActionsApi(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_CREATE_BUDGET_ACTION = "AWSBudgetServiceGateway.CreateBudgetAction"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceBudgetActionsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceBudgetActionsApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceBudgetActionsApi),
]
