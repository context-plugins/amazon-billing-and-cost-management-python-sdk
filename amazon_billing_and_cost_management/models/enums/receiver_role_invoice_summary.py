from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReceiverRoleInvoiceSummary(str, Enum):
    """The role of the invoice receiver."""

    SELLER = "SELLER"
    RESELLER = "RESELLER"
    BUYER = "BUYER"

    __str__ = str.__str__


ReceiverRoleInvoiceSummaryOrStr: TypeAlias = Annotated[
    ReceiverRoleInvoiceSummary | str, open_enum_validator(ReceiverRoleInvoiceSummary)
]
