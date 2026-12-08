from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateInvoiceUnit(str, Enum):
    INVOICING_UPDATE_INVOICE_UNIT = "Invoicing.UpdateInvoiceUnit"

    __str__ = str.__str__


XAmzTargetUpdateInvoiceUnitOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateInvoiceUnit | str, open_enum_validator(XAmzTargetUpdateInvoiceUnit)
]
