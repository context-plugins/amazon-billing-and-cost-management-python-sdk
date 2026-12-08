from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAnomalies(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_ANOMALIES = "AWSInsightsIndexService.GetAnomalies"

    __str__ = str.__str__


XAmzTargetGetAnomaliesOrStr: TypeAlias = Annotated[
    XAmzTargetGetAnomalies | str, open_enum_validator(XAmzTargetGetAnomalies)
]
