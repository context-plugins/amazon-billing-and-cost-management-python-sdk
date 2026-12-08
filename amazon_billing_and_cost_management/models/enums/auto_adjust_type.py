from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoAdjustType(str, Enum):
    """The string that defines whether your budget auto-adjusts based on historical or forecasted data."""

    HISTORICAL = "HISTORICAL"
    FORECAST = "FORECAST"

    __str__ = str.__str__


AutoAdjustTypeOrStr: TypeAlias = Annotated[AutoAdjustType | str, open_enum_validator(AutoAdjustType)]
