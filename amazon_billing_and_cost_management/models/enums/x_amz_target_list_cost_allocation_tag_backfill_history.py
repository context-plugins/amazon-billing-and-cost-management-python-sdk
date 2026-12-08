from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCostAllocationTagBackfillHistory(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_LIST_COST_ALLOCATION_TAG_BACKFILL_HISTORY = "AWSInsightsIndexService.ListCostAllocationTagBackfillHistory"

    __str__ = str.__str__


XAmzTargetListCostAllocationTagBackfillHistoryOrStr: TypeAlias = Annotated[
    XAmzTargetListCostAllocationTagBackfillHistory | str,
    open_enum_validator(XAmzTargetListCostAllocationTagBackfillHistory),
]
