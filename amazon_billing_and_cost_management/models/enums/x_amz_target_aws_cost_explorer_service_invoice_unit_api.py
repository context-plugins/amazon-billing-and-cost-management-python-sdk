from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceInvoiceUnitApi(str, Enum):
    INVOICING_CREATE_INVOICE_UNIT = "Invoicing.CreateInvoiceUnit"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceInvoiceUnitApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceInvoiceUnitApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceInvoiceUnitApi),
]
