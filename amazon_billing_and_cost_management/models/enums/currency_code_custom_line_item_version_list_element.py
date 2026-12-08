from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyCodeCustomLineItemVersionListElement(str, Enum):
    """The charge value currency of the custom line item."""

    USD = "USD"
    CNY = "CNY"

    __str__ = str.__str__


CurrencyCodeCustomLineItemVersionListElementOrStr: TypeAlias = Annotated[
    CurrencyCodeCustomLineItemVersionListElement | str,
    open_enum_validator(CurrencyCodeCustomLineItemVersionListElement),
]
