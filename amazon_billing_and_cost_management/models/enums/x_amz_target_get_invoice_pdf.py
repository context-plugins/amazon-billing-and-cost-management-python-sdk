from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInvoicePdf(str, Enum):
    INVOICING_GET_INVOICE_PDF = "Invoicing.GetInvoicePDF"

    __str__ = str.__str__


XAmzTargetGetInvoicePdfOrStr: TypeAlias = Annotated[
    XAmzTargetGetInvoicePdf | str, open_enum_validator(XAmzTargetGetInvoicePdf)
]
