from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CostCurrency(str, Enum):
    """The currency of the estimated cost."""

    USD = "USD"

    __str__ = str.__str__


CostCurrencyOrStr: TypeAlias = Annotated[CostCurrency | str, open_enum_validator(CostCurrency)]
