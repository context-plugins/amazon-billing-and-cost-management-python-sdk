from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyCny(str, Enum):
    """The currency."""

    CNY = "CNY"
    USD = "USD"
    EUR = "EUR"

    __str__ = str.__str__


CurrencyCnyOrStr: TypeAlias = Annotated[CurrencyCny | str, open_enum_validator(CurrencyCny)]
