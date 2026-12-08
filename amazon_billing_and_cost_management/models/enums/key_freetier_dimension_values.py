from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyFreetierDimensionValues(str, Enum):
    """The name of the dimension that you want to filter on."""

    SERVICE = "SERVICE"
    OPERATION = "OPERATION"
    USAGE_TYPE = "USAGE_TYPE"
    REGION = "REGION"
    FREE_TIER_TYPE = "FREE_TIER_TYPE"
    DESCRIPTION = "DESCRIPTION"
    USAGE_PERCENTAGE = "USAGE_PERCENTAGE"

    __str__ = str.__str__


KeyFreetierDimensionValuesOrStr: TypeAlias = Annotated[
    KeyFreetierDimensionValues | str, open_enum_validator(KeyFreetierDimensionValues)
]
