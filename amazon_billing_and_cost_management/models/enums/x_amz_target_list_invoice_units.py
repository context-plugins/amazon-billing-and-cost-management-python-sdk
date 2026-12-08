from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListInvoiceUnits(str, Enum):
    INVOICING_LIST_INVOICE_UNITS = "Invoicing.ListInvoiceUnits"

    __str__ = str.__str__


XAmzTargetListInvoiceUnitsOrStr: TypeAlias = Annotated[
    XAmzTargetListInvoiceUnits | str, open_enum_validator(XAmzTargetListInvoiceUnits)
]
