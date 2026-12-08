from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInvoiceUnit(str, Enum):
    INVOICING_GET_INVOICE_UNIT = "Invoicing.GetInvoiceUnit"

    __str__ = str.__str__


XAmzTargetGetInvoiceUnitOrStr: TypeAlias = Annotated[
    XAmzTargetGetInvoiceUnit | str, open_enum_validator(XAmzTargetGetInvoiceUnit)
]
