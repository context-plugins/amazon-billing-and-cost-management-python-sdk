from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricAwsCostExplorerServiceDashboardApi(str, Enum):
    AMORTIZED_COST = "AmortizedCost"
    BLENDED_COST = "BlendedCost"
    NET_AMORTIZED_COST = "NetAmortizedCost"
    NET_UNBLENDED_COST = "NetUnblendedCost"
    NORMALIZED_USAGE_AMOUNT = "NormalizedUsageAmount"
    UNBLENDED_COST = "UnblendedCost"
    USAGE_QUANTITY = "UsageQuantity"
    SPEND_COVERED_BY_SAVINGS_PLANS = "SpendCoveredBySavingsPlans"
    HOUR = "Hour"
    UNIT = "Unit"
    COST = "Cost"

    __str__ = str.__str__


MetricAwsCostExplorerServiceDashboardApiOrStr: TypeAlias = Annotated[
    MetricAwsCostExplorerServiceDashboardApi | str, open_enum_validator(MetricAwsCostExplorerServiceDashboardApi)
]
