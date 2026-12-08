from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InvoiceType(str, Enum):
    """The type of invoice."""

    INVOICE = "INVOICE"
    CREDIT_MEMO = "CREDIT_MEMO"
    PAYMENT_RECEIPT = "PAYMENT_RECEIPT"

    __str__ = str.__str__


InvoiceTypeOrStr: TypeAlias = Annotated[InvoiceType | str, open_enum_validator(InvoiceType)]
