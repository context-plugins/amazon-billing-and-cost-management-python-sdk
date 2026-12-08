from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Metric(str, Enum):
    BLENDED_COST = "BlendedCost"
    UNBLENDED_COST = "UnblendedCost"
    AMORTIZED_COST = "AmortizedCost"
    NET_UNBLENDED_COST = "NetUnblendedCost"
    NET_AMORTIZED_COST = "NetAmortizedCost"
    USAGE_QUANTITY = "UsageQuantity"
    NORMALIZED_USAGE_AMOUNT = "NormalizedUsageAmount"
    HOURS = "Hours"

    __str__ = str.__str__


MetricOrStr: TypeAlias = Annotated[Metric | str, open_enum_validator(Metric)]
