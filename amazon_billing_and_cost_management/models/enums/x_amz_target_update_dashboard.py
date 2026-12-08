from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDashboard(str, Enum):
    AWSBCM_DASHBOARDS_SERVICE_UPDATE_DASHBOARD = "AWSBCMDashboardsService.UpdateDashboard"

    __str__ = str.__str__


XAmzTargetUpdateDashboardOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDashboard | str, open_enum_validator(XAmzTargetUpdateDashboard)
]
