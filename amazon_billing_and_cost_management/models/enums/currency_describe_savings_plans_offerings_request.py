from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyDescribeSavingsPlansOfferingsRequest(str, Enum):
    CNY = "CNY"
    USD = "USD"
    EUR = "EUR"

    __str__ = str.__str__


CurrencyDescribeSavingsPlansOfferingsRequestOrStr: TypeAlias = Annotated[
    CurrencyDescribeSavingsPlansOfferingsRequest | str,
    open_enum_validator(CurrencyDescribeSavingsPlansOfferingsRequest),
]
