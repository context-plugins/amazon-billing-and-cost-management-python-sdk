from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SavingsEstimationModeUpdatePreferencesResponse(str, Enum):
    """Shows the status of the "savings estimation mode" preference."""

    BEFORE_DISCOUNTS = "BeforeDiscounts"
    AFTER_DISCOUNTS = "AfterDiscounts"

    __str__ = str.__str__


SavingsEstimationModeUpdatePreferencesResponseOrStr: TypeAlias = Annotated[
    SavingsEstimationModeUpdatePreferencesResponse | str,
    open_enum_validator(SavingsEstimationModeUpdatePreferencesResponse),
]
