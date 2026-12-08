from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteInvoiceUnit(str, Enum):
    INVOICING_DELETE_INVOICE_UNIT = "Invoicing.DeleteInvoiceUnit"

    __str__ = str.__str__


XAmzTargetDeleteInvoiceUnitOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteInvoiceUnit | str, open_enum_validator(XAmzTargetDeleteInvoiceUnit)
]
