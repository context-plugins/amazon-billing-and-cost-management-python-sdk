from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateAnomalyMonitor(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_UPDATE_ANOMALY_MONITOR = "AWSInsightsIndexService.UpdateAnomalyMonitor"

    __str__ = str.__str__


XAmzTargetUpdateAnomalyMonitorOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateAnomalyMonitor | str, open_enum_validator(XAmzTargetUpdateAnomalyMonitor)
]
