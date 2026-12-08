from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAccountActivities(str, Enum):
    AWS_FREE_TIER_SERVICE_LIST_ACCOUNT_ACTIVITIES = "AWSFreeTierService.ListAccountActivities"

    __str__ = str.__str__


XAmzTargetListAccountActivitiesOrStr: TypeAlias = Annotated[
    XAmzTargetListAccountActivities | str, open_enum_validator(XAmzTargetListAccountActivities)
]
