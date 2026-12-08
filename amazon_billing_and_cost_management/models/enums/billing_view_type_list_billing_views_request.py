from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingViewTypeListBillingViewsRequest(str, Enum):
    PRIMARY = "PRIMARY"
    BILLING_GROUP = "BILLING_GROUP"
    CUSTOM = "CUSTOM"
    BILLING_TRANSFER = "BILLING_TRANSFER"
    BILLING_TRANSFER_SHOWBACK = "BILLING_TRANSFER_SHOWBACK"

    __str__ = str.__str__


BillingViewTypeListBillingViewsRequestOrStr: TypeAlias = Annotated[
    BillingViewTypeListBillingViewsRequest | str, open_enum_validator(BillingViewTypeListBillingViewsRequest)
]
