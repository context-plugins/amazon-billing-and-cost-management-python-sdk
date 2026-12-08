from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingViewType(str, Enum):
    """The type of billing group."""

    PRIMARY = "PRIMARY"
    BILLING_GROUP = "BILLING_GROUP"
    CUSTOM = "CUSTOM"
    BILLING_TRANSFER = "BILLING_TRANSFER"
    BILLING_TRANSFER_SHOWBACK = "BILLING_TRANSFER_SHOWBACK"

    __str__ = str.__str__


BillingViewTypeOrStr: TypeAlias = Annotated[BillingViewType | str, open_enum_validator(BillingViewType)]
