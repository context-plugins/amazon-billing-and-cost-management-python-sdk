from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpgradeAccountPlan(str, Enum):
    AWS_FREE_TIER_SERVICE_UPGRADE_ACCOUNT_PLAN = "AWSFreeTierService.UpgradeAccountPlan"

    __str__ = str.__str__


XAmzTargetUpgradeAccountPlanOrStr: TypeAlias = Annotated[
    XAmzTargetUpgradeAccountPlan | str, open_enum_validator(XAmzTargetUpgradeAccountPlan)
]
