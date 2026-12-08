from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InvoiceFrequency(str, Enum):
    """The frequency of the invoice."""

    ONE_TIME = "ONE_TIME"
    RECURRING = "RECURRING"

    __str__ = str.__str__


InvoiceFrequencyOrStr: TypeAlias = Annotated[InvoiceFrequency | str, open_enum_validator(InvoiceFrequency)]
