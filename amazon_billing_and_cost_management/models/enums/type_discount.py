from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDiscount(str, Enum):
    """The new pricing rule type."""

    MARKUP = "MARKUP"
    DISCOUNT = "DISCOUNT"
    TIERING = "TIERING"

    __str__ = str.__str__


TypeDiscountOrStr: TypeAlias = Annotated[TypeDiscount | str, open_enum_validator(TypeDiscount)]
