from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VisualType(str, Enum):
    """The type of visualization to use for the data."""

    LINE = "LINE"
    BAR = "BAR"
    STACK = "STACK"

    __str__ = str.__str__


VisualTypeOrStr: TypeAlias = Annotated[VisualType | str, open_enum_validator(VisualType)]
