from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMarkup(str, Enum):
    """The type of pricing rule."""

    MARKUP = "MARKUP"
    DISCOUNT = "DISCOUNT"
    TIERING = "TIERING"

    __str__ = str.__str__


TypeMarkupOrStr: TypeAlias = Annotated[TypeMarkup | str, open_enum_validator(TypeMarkup)]
