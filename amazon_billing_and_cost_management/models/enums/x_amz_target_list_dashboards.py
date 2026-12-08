from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDashboards(str, Enum):
    AWSBCM_DASHBOARDS_SERVICE_LIST_DASHBOARDS = "AWSBCMDashboardsService.ListDashboards"

    __str__ = str.__str__


XAmzTargetListDashboardsOrStr: TypeAlias = Annotated[
    XAmzTargetListDashboards | str, open_enum_validator(XAmzTargetListDashboards)
]
