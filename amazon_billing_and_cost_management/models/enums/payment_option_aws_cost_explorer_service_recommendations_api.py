from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentOptionAwsCostExplorerServiceRecommendationsApi(str, Enum):
    """The reservation purchase option that you want recommendations for."""

    NO_UPFRONT = "NO_UPFRONT"
    PARTIAL_UPFRONT = "PARTIAL_UPFRONT"
    ALL_UPFRONT = "ALL_UPFRONT"
    LIGHT_UTILIZATION = "LIGHT_UTILIZATION"
    MEDIUM_UTILIZATION = "MEDIUM_UTILIZATION"
    HEAVY_UTILIZATION = "HEAVY_UTILIZATION"

    __str__ = str.__str__


PaymentOptionAwsCostExplorerServiceRecommendationsApiOrStr: TypeAlias = Annotated[
    PaymentOptionAwsCostExplorerServiceRecommendationsApi | str,
    open_enum_validator(PaymentOptionAwsCostExplorerServiceRecommendationsApi),
]
