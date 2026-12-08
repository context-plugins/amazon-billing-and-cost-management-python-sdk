from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceOperationsApi(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_PROVIDE_ANOMALY_FEEDBACK = "AWSInsightsIndexService.ProvideAnomalyFeedback"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceOperationsApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceOperationsApi),
]
