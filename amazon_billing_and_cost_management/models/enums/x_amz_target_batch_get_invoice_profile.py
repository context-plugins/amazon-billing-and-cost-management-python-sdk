from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchGetInvoiceProfile(str, Enum):
    INVOICING_BATCH_GET_INVOICE_PROFILE = "Invoicing.BatchGetInvoiceProfile"

    __str__ = str.__str__


XAmzTargetBatchGetInvoiceProfileOrStr: TypeAlias = Annotated[
    XAmzTargetBatchGetInvoiceProfile | str, open_enum_validator(XAmzTargetBatchGetInvoiceProfile)
]
