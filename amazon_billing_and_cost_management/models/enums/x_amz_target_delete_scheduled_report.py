from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteScheduledReport(str, Enum):
    AWSBCM_DASHBOARDS_SERVICE_DELETE_SCHEDULED_REPORT = "AWSBCMDashboardsService.DeleteScheduledReport"

    __str__ = str.__str__


XAmzTargetDeleteScheduledReportOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteScheduledReport | str, open_enum_validator(XAmzTargetDeleteScheduledReport)
]
