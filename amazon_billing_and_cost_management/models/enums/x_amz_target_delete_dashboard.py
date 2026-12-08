from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDashboard(str, Enum):
    AWSBCM_DASHBOARDS_SERVICE_DELETE_DASHBOARD = "AWSBCMDashboardsService.DeleteDashboard"

    __str__ = str.__str__


XAmzTargetDeleteDashboardOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDashboard | str, open_enum_validator(XAmzTargetDeleteDashboard)
]
