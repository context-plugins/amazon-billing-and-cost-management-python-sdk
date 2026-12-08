from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAccountPlanState(str, Enum):
    AWS_FREE_TIER_SERVICE_GET_ACCOUNT_PLAN_STATE = "AWSFreeTierService.GetAccountPlanState"

    __str__ = str.__str__


XAmzTargetGetAccountPlanStateOrStr: TypeAlias = Annotated[
    XAmzTargetGetAccountPlanState | str, open_enum_validator(XAmzTargetGetAccountPlanState)
]
