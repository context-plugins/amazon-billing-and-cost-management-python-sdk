from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentOptionReservationPurchaseRecommendation(str, Enum):
    """The payment option for the reservation (for example, AllUpfront or NoUpfront)."""

    NO_UPFRONT = "NO_UPFRONT"
    PARTIAL_UPFRONT = "PARTIAL_UPFRONT"
    ALL_UPFRONT = "ALL_UPFRONT"
    LIGHT_UTILIZATION = "LIGHT_UTILIZATION"
    MEDIUM_UTILIZATION = "MEDIUM_UTILIZATION"
    HEAVY_UTILIZATION = "HEAVY_UTILIZATION"

    __str__ = str.__str__


PaymentOptionReservationPurchaseRecommendationOrStr: TypeAlias = Annotated[
    PaymentOptionReservationPurchaseRecommendation | str,
    open_enum_validator(PaymentOptionReservationPurchaseRecommendation),
]
