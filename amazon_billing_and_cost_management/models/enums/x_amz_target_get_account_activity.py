from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAccountActivity(str, Enum):
    AWS_FREE_TIER_SERVICE_GET_ACCOUNT_ACTIVITY = "AWSFreeTierService.GetAccountActivity"

    __str__ = str.__str__


XAmzTargetGetAccountActivityOrStr: TypeAlias = Annotated[
    XAmzTargetGetAccountActivity | str, open_enum_validator(XAmzTargetGetAccountActivity)
]
