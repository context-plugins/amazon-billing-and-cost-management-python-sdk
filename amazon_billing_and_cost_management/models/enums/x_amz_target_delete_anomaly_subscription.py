from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteAnomalySubscription(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_DELETE_ANOMALY_SUBSCRIPTION = "AWSInsightsIndexService.DeleteAnomalySubscription"

    __str__ = str.__str__


XAmzTargetDeleteAnomalySubscriptionOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteAnomalySubscription | str, open_enum_validator(XAmzTargetDeleteAnomalySubscription)
]
