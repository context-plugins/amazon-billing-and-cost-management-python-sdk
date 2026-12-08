from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SavingsEstimationMode(str, Enum):
    """Retrieves the status of the "savings estimation mode" preference."""

    BEFORE_DISCOUNTS = "BeforeDiscounts"
    AFTER_DISCOUNTS = "AfterDiscounts"

    __str__ = str.__str__


SavingsEstimationModeOrStr: TypeAlias = Annotated[
    SavingsEstimationMode | str, open_enum_validator(SavingsEstimationMode)
]
