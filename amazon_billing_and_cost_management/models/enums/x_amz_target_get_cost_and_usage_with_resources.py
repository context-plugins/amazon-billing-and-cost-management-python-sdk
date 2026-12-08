from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCostAndUsageWithResources(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_COST_AND_USAGE_WITH_RESOURCES = "AWSInsightsIndexService.GetCostAndUsageWithResources"

    __str__ = str.__str__


XAmzTargetGetCostAndUsageWithResourcesOrStr: TypeAlias = Annotated[
    XAmzTargetGetCostAndUsageWithResources | str, open_enum_validator(XAmzTargetGetCostAndUsageWithResources)
]
