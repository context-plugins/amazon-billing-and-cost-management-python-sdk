from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListEfficiencyMetrics(str, Enum):
    COST_OPTIMIZATION_HUB_SERVICE_LIST_EFFICIENCY_METRICS = "CostOptimizationHubService.ListEfficiencyMetrics"

    __str__ = str.__str__


XAmzTargetListEfficiencyMetricsOrStr: TypeAlias = Annotated[
    XAmzTargetListEfficiencyMetrics | str, open_enum_validator(XAmzTargetListEfficiencyMetrics)
]
