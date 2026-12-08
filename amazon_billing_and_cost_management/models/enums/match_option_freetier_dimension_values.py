from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchOptionFreetierDimensionValues(str, Enum):
    EQUALS = "EQUALS"
    STARTS_WITH = "STARTS_WITH"
    ENDS_WITH = "ENDS_WITH"
    CONTAINS = "CONTAINS"
    GREATER_THAN_OR_EQUAL = "GREATER_THAN_OR_EQUAL"

    __str__ = str.__str__


MatchOptionFreetierDimensionValuesOrStr: TypeAlias = Annotated[
    MatchOptionFreetierDimensionValues | str, open_enum_validator(MatchOptionFreetierDimensionValues)
]
