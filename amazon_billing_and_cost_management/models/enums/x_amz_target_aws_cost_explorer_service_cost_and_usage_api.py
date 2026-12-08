from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceCostAndUsageApi(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_COST_AND_USAGE = "AWSInsightsIndexService.GetCostAndUsage"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceCostAndUsageApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceCostAndUsageApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceCostAndUsageApi),
]
