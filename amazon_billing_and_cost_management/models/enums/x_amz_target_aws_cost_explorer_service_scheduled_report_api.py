from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceScheduledReportApi(str, Enum):
    AWSBCM_DASHBOARDS_SERVICE_CREATE_SCHEDULED_REPORT = "AWSBCMDashboardsService.CreateScheduledReport"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceScheduledReportApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceScheduledReportApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceScheduledReportApi),
]
