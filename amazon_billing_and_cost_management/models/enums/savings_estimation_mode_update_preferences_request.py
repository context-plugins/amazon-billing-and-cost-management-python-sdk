from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SavingsEstimationModeUpdatePreferencesRequest(str, Enum):
    """Sets the "savings estimation mode" preference."""

    BEFORE_DISCOUNTS = "BeforeDiscounts"
    AFTER_DISCOUNTS = "AfterDiscounts"

    __str__ = str.__str__


SavingsEstimationModeUpdatePreferencesRequestOrStr: TypeAlias = Annotated[
    SavingsEstimationModeUpdatePreferencesRequest | str,
    open_enum_validator(SavingsEstimationModeUpdatePreferencesRequest),
]
