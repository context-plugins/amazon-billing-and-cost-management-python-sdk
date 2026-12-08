from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartCostAllocationTagBackfill(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_START_COST_ALLOCATION_TAG_BACKFILL = "AWSInsightsIndexService.StartCostAllocationTagBackfill"

    __str__ = str.__str__


XAmzTargetStartCostAllocationTagBackfillOrStr: TypeAlias = Annotated[
    XAmzTargetStartCostAllocationTagBackfill | str, open_enum_validator(XAmzTargetStartCostAllocationTagBackfill)
]
