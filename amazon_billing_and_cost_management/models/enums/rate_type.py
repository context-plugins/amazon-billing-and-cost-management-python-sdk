from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RateType(str, Enum):
    """The type of pricing rates to use for the estimate."""

    BEFORE_DISCOUNTS = "BEFORE_DISCOUNTS"
    AFTER_DISCOUNTS = "AFTER_DISCOUNTS"
    AFTER_DISCOUNTS_AND_COMMITMENTS = "AFTER_DISCOUNTS_AND_COMMITMENTS"

    __str__ = str.__str__


RateTypeOrStr: TypeAlias = Annotated[RateType | str, open_enum_validator(RateType)]
