from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExecuteScheduledReport(str, Enum):
    AWSBCM_DASHBOARDS_SERVICE_EXECUTE_SCHEDULED_REPORT = "AWSBCMDashboardsService.ExecuteScheduledReport"

    __str__ = str.__str__


XAmzTargetExecuteScheduledReportOrStr: TypeAlias = Annotated[
    XAmzTargetExecuteScheduledReport | str, open_enum_validator(XAmzTargetExecuteScheduledReport)
]
