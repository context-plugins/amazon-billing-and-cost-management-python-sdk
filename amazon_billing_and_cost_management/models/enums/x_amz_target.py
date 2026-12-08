from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_CREATE_ANOMALY_MONITOR = "AWSInsightsIndexService.CreateAnomalyMonitor"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
