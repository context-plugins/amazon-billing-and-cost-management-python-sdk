from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DocumentTypeInvoiceConfiguration(str, Enum):
    AWS_CLOUD_INVOICE = "AWS_CLOUD_INVOICE"
    AWS_CLOUD_CREDIT_MEMO = "AWS_CLOUD_CREDIT_MEMO"
    AWS_MARKETPLACE_INVOICE = "AWS_MARKETPLACE_INVOICE"
    AWS_MARKETPLACE_CREDIT_MEMO = "AWS_MARKETPLACE_CREDIT_MEMO"
    AWS_REQUEST_FOR_PAYMENT = "AWS_REQUEST_FOR_PAYMENT"

    __str__ = str.__str__


DocumentTypeInvoiceConfigurationOrStr: TypeAlias = Annotated[
    DocumentTypeInvoiceConfiguration | str, open_enum_validator(DocumentTypeInvoiceConfiguration)
]
