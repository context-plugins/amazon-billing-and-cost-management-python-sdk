from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DocumentType(str, Enum):
    """The type of tax document. For Chile, this can be Invoice or Receipt."""

    INVOICE = "Invoice"
    RECEIPT = "Receipt"

    __str__ = str.__str__


DocumentTypeOrStr: TypeAlias = Annotated[DocumentType | str, open_enum_validator(DocumentType)]
