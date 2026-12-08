from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListInvoiceSummaries(str, Enum):
    INVOICING_LIST_INVOICE_SUMMARIES = "Invoicing.ListInvoiceSummaries"

    __str__ = str.__str__


XAmzTargetListInvoiceSummariesOrStr: TypeAlias = Annotated[
    XAmzTargetListInvoiceSummaries | str, open_enum_validator(XAmzTargetListInvoiceSummaries)
]
