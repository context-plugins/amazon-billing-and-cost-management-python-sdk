from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyCode(str, Enum):
    """The custom line item's charge value currency. Only one of the valid values can be used."""

    USD = "USD"
    CNY = "CNY"

    __str__ = str.__str__


CurrencyCodeOrStr: TypeAlias = Annotated[CurrencyCode | str, open_enum_validator(CurrencyCode)]
