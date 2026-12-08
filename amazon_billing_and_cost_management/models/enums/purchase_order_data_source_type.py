from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PurchaseOrderDataSourceType(str, Enum):
    """The type of source for purchase order data."""

    ASSOCIATED_PURCHASE_ORDER_REQUIRED = "ASSOCIATED_PURCHASE_ORDER_REQUIRED"
    PURCHASE_ORDER_NOT_REQUIRED = "PURCHASE_ORDER_NOT_REQUIRED"

    __str__ = str.__str__


PurchaseOrderDataSourceTypeOrStr: TypeAlias = Annotated[
    PurchaseOrderDataSourceType | str, open_enum_validator(PurchaseOrderDataSourceType)
]
