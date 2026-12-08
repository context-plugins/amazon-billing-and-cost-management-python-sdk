from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListEnrollmentStatuses(str, Enum):
    COST_OPTIMIZATION_HUB_SERVICE_LIST_ENROLLMENT_STATUSES = "CostOptimizationHubService.ListEnrollmentStatuses"

    __str__ = str.__str__


XAmzTargetListEnrollmentStatusesOrStr: TypeAlias = Annotated[
    XAmzTargetListEnrollmentStatuses | str, open_enum_validator(XAmzTargetListEnrollmentStatuses)
]
