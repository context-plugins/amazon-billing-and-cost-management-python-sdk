from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteAnomalyMonitor(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_DELETE_ANOMALY_MONITOR = "AWSInsightsIndexService.DeleteAnomalyMonitor"

    __str__ = str.__str__


XAmzTargetDeleteAnomalyMonitorOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteAnomalyMonitor | str, open_enum_validator(XAmzTargetDeleteAnomalyMonitor)
]
