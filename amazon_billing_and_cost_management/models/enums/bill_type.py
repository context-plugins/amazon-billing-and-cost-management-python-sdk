from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillType(str, Enum):
    """The type of the bill."""

    ANNIVERSARY = "ANNIVERSARY"
    PURCHASE = "PURCHASE"
    REFUND = "REFUND"

    __str__ = str.__str__


BillTypeOrStr: TypeAlias = Annotated[BillType | str, open_enum_validator(BillType)]
