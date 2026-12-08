from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentOptionRecommendationDetailData(str, Enum):
    """The payment option for the commitment (for example, All Upfront or No Upfront)."""

    NO_UPFRONT = "NO_UPFRONT"
    PARTIAL_UPFRONT = "PARTIAL_UPFRONT"
    ALL_UPFRONT = "ALL_UPFRONT"
    LIGHT_UTILIZATION = "LIGHT_UTILIZATION"
    MEDIUM_UTILIZATION = "MEDIUM_UTILIZATION"
    HEAVY_UTILIZATION = "HEAVY_UTILIZATION"

    __str__ = str.__str__


PaymentOptionRecommendationDetailDataOrStr: TypeAlias = Annotated[
    PaymentOptionRecommendationDetailData | str, open_enum_validator(PaymentOptionRecommendationDetailData)
]
