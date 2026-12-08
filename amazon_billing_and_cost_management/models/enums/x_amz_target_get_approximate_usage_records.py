from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetApproximateUsageRecords(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_APPROXIMATE_USAGE_RECORDS = "AWSInsightsIndexService.GetApproximateUsageRecords"

    __str__ = str.__str__


XAmzTargetGetApproximateUsageRecordsOrStr: TypeAlias = Annotated[
    XAmzTargetGetApproximateUsageRecords | str, open_enum_validator(XAmzTargetGetApproximateUsageRecords)
]
