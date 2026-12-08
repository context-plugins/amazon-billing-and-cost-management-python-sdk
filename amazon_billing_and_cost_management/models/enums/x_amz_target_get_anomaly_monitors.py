from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAnomalyMonitors(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_ANOMALY_MONITORS = "AWSInsightsIndexService.GetAnomalyMonitors"

    __str__ = str.__str__


XAmzTargetGetAnomalyMonitorsOrStr: TypeAlias = Annotated[
    XAmzTargetGetAnomalyMonitors | str, open_enum_validator(XAmzTargetGetAnomalyMonitors)
]
