from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MultiplierType(str, Enum):
    """The type of the multiplier. A value of PERCENTAGE applies a percentage of a value. A value of CURRENCY_AMOUNT
    applies a currency amount per unit of attestation input. The terms of the contract define this value."""

    PERCENTAGE = "PERCENTAGE"
    CURRENCY_AMOUNT = "CURRENCY_AMOUNT"

    __str__ = str.__str__


MultiplierTypeOrStr: TypeAlias = Annotated[MultiplierType | str, open_enum_validator(MultiplierType)]
