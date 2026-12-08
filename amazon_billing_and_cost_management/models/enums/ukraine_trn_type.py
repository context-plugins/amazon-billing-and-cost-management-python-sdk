from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UkraineTrnType(str, Enum):
    """The tax registration type."""

    BUSINESS = "Business"
    INDIVIDUAL = "Individual"

    __str__ = str.__str__


UkraineTrnTypeOrStr: TypeAlias = Annotated[UkraineTrnType | str, open_enum_validator(UkraineTrnType)]
