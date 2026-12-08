from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentOptionDescribeSavingsPlansOfferingsRequest(str, Enum):
    ALL_UPFRONT = "All Upfront"
    PARTIAL_UPFRONT = "Partial Upfront"
    NO_UPFRONT = "No Upfront"

    __str__ = str.__str__


PaymentOptionDescribeSavingsPlansOfferingsRequestOrStr: TypeAlias = Annotated[
    PaymentOptionDescribeSavingsPlansOfferingsRequest | str,
    open_enum_validator(PaymentOptionDescribeSavingsPlansOfferingsRequest),
]
