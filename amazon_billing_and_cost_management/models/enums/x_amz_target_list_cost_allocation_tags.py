from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCostAllocationTags(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_LIST_COST_ALLOCATION_TAGS = "AWSInsightsIndexService.ListCostAllocationTags"

    __str__ = str.__str__


XAmzTargetListCostAllocationTagsOrStr: TypeAlias = Annotated[
    XAmzTargetListCostAllocationTags | str, open_enum_validator(XAmzTargetListCostAllocationTags)
]
