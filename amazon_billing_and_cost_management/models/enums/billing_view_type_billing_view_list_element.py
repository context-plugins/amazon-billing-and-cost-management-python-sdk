from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingViewTypeBillingViewListElement(str, Enum):
    """The type of billing view."""

    PRIMARY = "PRIMARY"
    BILLING_GROUP = "BILLING_GROUP"
    CUSTOM = "CUSTOM"
    BILLING_TRANSFER = "BILLING_TRANSFER"
    BILLING_TRANSFER_SHOWBACK = "BILLING_TRANSFER_SHOWBACK"

    __str__ = str.__str__


BillingViewTypeBillingViewListElementOrStr: TypeAlias = Annotated[
    BillingViewTypeBillingViewListElement | str, open_enum_validator(BillingViewTypeBillingViewListElement)
]
