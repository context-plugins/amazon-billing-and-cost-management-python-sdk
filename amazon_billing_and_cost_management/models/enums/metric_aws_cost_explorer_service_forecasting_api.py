from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricAwsCostExplorerServiceForecastingApi(str, Enum):
    """Which metric Cost Explorer uses to create your forecast. For more information about blended and unblended rates,
    see Why does the "blended" annotation appear on some line items in my bill?. Valid values for a GetCostForecast call
    are the following: AMORTIZED_COST BLENDED_COST NET_AMORTIZED_COST NET_UNBLENDED_COST UNBLENDED_COST"""

    BLENDED_COST = "BLENDED_COST"
    UNBLENDED_COST = "UNBLENDED_COST"
    AMORTIZED_COST = "AMORTIZED_COST"
    NET_UNBLENDED_COST = "NET_UNBLENDED_COST"
    NET_AMORTIZED_COST = "NET_AMORTIZED_COST"
    USAGE_QUANTITY = "USAGE_QUANTITY"
    NORMALIZED_USAGE_AMOUNT = "NORMALIZED_USAGE_AMOUNT"

    __str__ = str.__str__


MetricAwsCostExplorerServiceForecastingApiOrStr: TypeAlias = Annotated[
    MetricAwsCostExplorerServiceForecastingApi | str, open_enum_validator(MetricAwsCostExplorerServiceForecastingApi)
]
