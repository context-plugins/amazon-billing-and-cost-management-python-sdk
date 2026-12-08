from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RateTypeVariantExqome(str, Enum):
    """The type of pricing rates used for the estimate."""

    BEFORE_DISCOUNTS = "BEFORE_DISCOUNTS"
    AFTER_DISCOUNTS = "AFTER_DISCOUNTS"
    AFTER_DISCOUNTS_AND_COMMITMENTS = "AFTER_DISCOUNTS_AND_COMMITMENTS"

    __str__ = str.__str__


RateTypeVariantExqomeOrStr: TypeAlias = Annotated[
    RateTypeVariantExqome | str, open_enum_validator(RateTypeVariantExqome)
]
