from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAnomalySubscriptions(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_ANOMALY_SUBSCRIPTIONS = "AWSInsightsIndexService.GetAnomalySubscriptions"

    __str__ = str.__str__


XAmzTargetGetAnomalySubscriptionsOrStr: TypeAlias = Annotated[
    XAmzTargetGetAnomalySubscriptions | str, open_enum_validator(XAmzTargetGetAnomalySubscriptions)
]
