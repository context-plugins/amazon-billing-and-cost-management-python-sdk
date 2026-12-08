from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCostAndUsageComparisons(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_COST_AND_USAGE_COMPARISONS = "AWSInsightsIndexService.GetCostAndUsageComparisons"

    __str__ = str.__str__


XAmzTargetGetCostAndUsageComparisonsOrStr: TypeAlias = Annotated[
    XAmzTargetGetCostAndUsageComparisons | str, open_enum_validator(XAmzTargetGetCostAndUsageComparisons)
]
