from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricGetUsageForecastRequest(str, Enum):
    """Which metric Cost Explorer uses to create your forecast. Valid values for a GetUsageForecast call are the
    following: USAGE_QUANTITY NORMALIZED_USAGE_AMOUNT"""

    BLENDED_COST = "BLENDED_COST"
    UNBLENDED_COST = "UNBLENDED_COST"
    AMORTIZED_COST = "AMORTIZED_COST"
    NET_UNBLENDED_COST = "NET_UNBLENDED_COST"
    NET_AMORTIZED_COST = "NET_AMORTIZED_COST"
    USAGE_QUANTITY = "USAGE_QUANTITY"
    NORMALIZED_USAGE_AMOUNT = "NORMALIZED_USAGE_AMOUNT"

    __str__ = str.__str__


MetricGetUsageForecastRequestOrStr: TypeAlias = Annotated[
    MetricGetUsageForecastRequest | str, open_enum_validator(MetricGetUsageForecastRequest)
]
