from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateAnomalySubscription(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_CREATE_ANOMALY_SUBSCRIPTION = "AWSInsightsIndexService.CreateAnomalySubscription"

    __str__ = str.__str__


XAmzTargetCreateAnomalySubscriptionOrStr: TypeAlias = Annotated[
    XAmzTargetCreateAnomalySubscription | str, open_enum_validator(XAmzTargetCreateAnomalySubscription)
]
