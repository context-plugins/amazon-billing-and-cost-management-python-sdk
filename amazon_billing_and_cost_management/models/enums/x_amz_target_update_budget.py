from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateBudget(str, Enum):
    AWS_BUDGET_SERVICE_GATEWAY_UPDATE_BUDGET = "AWSBudgetServiceGateway.UpdateBudget"

    __str__ = str.__str__


XAmzTargetUpdateBudgetOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateBudget | str, open_enum_validator(XAmzTargetUpdateBudget)
]
