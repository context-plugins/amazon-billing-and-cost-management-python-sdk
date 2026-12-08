from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RateTypeUpdateWorkloadEstimateResponse(str, Enum):
    """The type of pricing rates used for the updated estimate."""

    BEFORE_DISCOUNTS = "BEFORE_DISCOUNTS"
    AFTER_DISCOUNTS = "AFTER_DISCOUNTS"
    AFTER_DISCOUNTS_AND_COMMITMENTS = "AFTER_DISCOUNTS_AND_COMMITMENTS"

    __str__ = str.__str__


RateTypeUpdateWorkloadEstimateResponseOrStr: TypeAlias = Annotated[
    RateTypeUpdateWorkloadEstimateResponse | str, open_enum_validator(RateTypeUpdateWorkloadEstimateResponse)
]
