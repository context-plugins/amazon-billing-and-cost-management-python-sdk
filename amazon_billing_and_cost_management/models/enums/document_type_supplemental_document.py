from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DocumentTypeSupplementalDocument(str, Enum):
    """The type of supplemental document."""

    GOVERNMENT_INVOICE = "GOVERNMENT_INVOICE"
    TAX_E_INVOICE = "TAX_E_INVOICE"
    PAYMENT_RECEIPT = "PAYMENT_RECEIPT"
    SUPPLEMENT = "SUPPLEMENT"

    __str__ = str.__str__


DocumentTypeSupplementalDocumentOrStr: TypeAlias = Annotated[
    DocumentTypeSupplementalDocument | str, open_enum_validator(DocumentTypeSupplementalDocument)
]
