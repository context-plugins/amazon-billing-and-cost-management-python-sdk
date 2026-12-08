from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListScheduledReports(str, Enum):
    AWSBCM_DASHBOARDS_SERVICE_LIST_SCHEDULED_REPORTS = "AWSBCMDashboardsService.ListScheduledReports"

    __str__ = str.__str__


XAmzTargetListScheduledReportsOrStr: TypeAlias = Annotated[
    XAmzTargetListScheduledReports | str, open_enum_validator(XAmzTargetListScheduledReports)
]
