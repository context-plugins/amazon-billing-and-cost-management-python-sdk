from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceDashboardApi(str, Enum):
    AWSBCM_DASHBOARDS_SERVICE_CREATE_DASHBOARD = "AWSBCMDashboardsService.CreateDashboard"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceDashboardApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceDashboardApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceDashboardApi),
]
