from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EinvoiceDeliveryAttachmentType(str, Enum):
    INVOICE_PDF = "INVOICE_PDF"
    RFP_PDF = "RFP_PDF"

    __str__ = str.__str__


EinvoiceDeliveryAttachmentTypeOrStr: TypeAlias = Annotated[
    EinvoiceDeliveryAttachmentType | str, open_enum_validator(EinvoiceDeliveryAttachmentType)
]
