from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentOptionGetSavingsPlansPurchaseRecommendationRequest(str, Enum):
    """The payment option that's used to generate these recommendations."""

    NO_UPFRONT = "NO_UPFRONT"
    PARTIAL_UPFRONT = "PARTIAL_UPFRONT"
    ALL_UPFRONT = "ALL_UPFRONT"
    LIGHT_UTILIZATION = "LIGHT_UTILIZATION"
    MEDIUM_UTILIZATION = "MEDIUM_UTILIZATION"
    HEAVY_UTILIZATION = "HEAVY_UTILIZATION"

    __str__ = str.__str__


PaymentOptionGetSavingsPlansPurchaseRecommendationRequestOrStr: TypeAlias = Annotated[
    PaymentOptionGetSavingsPlansPurchaseRecommendationRequest | str,
    open_enum_validator(PaymentOptionGetSavingsPlansPurchaseRecommendationRequest),
]
