from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateAnomalySubscription(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_UPDATE_ANOMALY_SUBSCRIPTION = "AWSInsightsIndexService.UpdateAnomalySubscription"

    __str__ = str.__str__


XAmzTargetUpdateAnomalySubscriptionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateAnomalySubscription | str, open_enum_validator(XAmzTargetUpdateAnomalySubscription)
]
