from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EinvoiceDeliveryStatus(str, Enum):
    """The e-invoice delivery status."""

    DELIVERED = "DELIVERED"
    NOT_DELIVERED = "NOT_DELIVERED"

    __str__ = str.__str__


EinvoiceDeliveryStatusOrStr: TypeAlias = Annotated[
    EinvoiceDeliveryStatus | str, open_enum_validator(EinvoiceDeliveryStatus)
]
