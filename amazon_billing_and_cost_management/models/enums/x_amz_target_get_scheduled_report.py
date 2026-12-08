from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetScheduledReport(str, Enum):
    AWSBCM_DASHBOARDS_SERVICE_GET_SCHEDULED_REPORT = "AWSBCMDashboardsService.GetScheduledReport"

    __str__ = str.__str__


XAmzTargetGetScheduledReportOrStr: TypeAlias = Annotated[
    XAmzTargetGetScheduledReport | str, open_enum_validator(XAmzTargetGetScheduledReport)
]
