from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateScheduledReport(str, Enum):
    AWSBCM_DASHBOARDS_SERVICE_UPDATE_SCHEDULED_REPORT = "AWSBCMDashboardsService.UpdateScheduledReport"

    __str__ = str.__str__


XAmzTargetUpdateScheduledReportOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateScheduledReport | str, open_enum_validator(XAmzTargetUpdateScheduledReport)
]
