from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateCostAllocationTagsStatus(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_UPDATE_COST_ALLOCATION_TAGS_STATUS = "AWSInsightsIndexService.UpdateCostAllocationTagsStatus"

    __str__ = str.__str__


XAmzTargetUpdateCostAllocationTagsStatusOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateCostAllocationTagsStatus | str, open_enum_validator(XAmzTargetUpdateCostAllocationTagsStatus)
]
