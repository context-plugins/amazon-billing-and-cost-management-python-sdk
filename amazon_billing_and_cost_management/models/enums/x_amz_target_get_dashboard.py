from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDashboard(str, Enum):
    AWSBCM_DASHBOARDS_SERVICE_GET_DASHBOARD = "AWSBCMDashboardsService.GetDashboard"

    __str__ = str.__str__


XAmzTargetGetDashboardOrStr: TypeAlias = Annotated[
    XAmzTargetGetDashboard | str, open_enum_validator(XAmzTargetGetDashboard)
]
