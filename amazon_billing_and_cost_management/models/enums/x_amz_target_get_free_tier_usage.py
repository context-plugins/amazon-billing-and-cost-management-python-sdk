from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetFreeTierUsage(str, Enum):
    AWS_FREE_TIER_SERVICE_GET_FREE_TIER_USAGE = "AWSFreeTierService.GetFreeTierUsage"

    __str__ = str.__str__


XAmzTargetGetFreeTierUsageOrStr: TypeAlias = Annotated[
    XAmzTargetGetFreeTierUsage | str, open_enum_validator(XAmzTargetGetFreeTierUsage)
]
