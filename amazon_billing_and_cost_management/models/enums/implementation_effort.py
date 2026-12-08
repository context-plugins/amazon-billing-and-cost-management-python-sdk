from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImplementationEffort(str, Enum):
    VERY_LOW = "VeryLow"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    VERY_HIGH = "VeryHigh"

    __str__ = str.__str__


ImplementationEffortOrStr: TypeAlias = Annotated[ImplementationEffort | str, open_enum_validator(ImplementationEffort)]
