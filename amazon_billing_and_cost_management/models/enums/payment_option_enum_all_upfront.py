from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentOptionEnumAllUpfront(str, Enum):
    """The payment option."""

    ALL_UPFRONT = "All Upfront"
    PARTIAL_UPFRONT = "Partial Upfront"
    NO_UPFRONT = "No Upfront"

    __str__ = str.__str__


PaymentOptionEnumAllUpfrontOrStr: TypeAlias = Annotated[
    PaymentOptionEnumAllUpfront | str, open_enum_validator(PaymentOptionEnumAllUpfront)
]
