from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EinvoiceDeliveryDocumentTypePurchaseOrderDataSource(str, Enum):
    """The type of e-invoice document that requires purchase order data."""

    AWS_CLOUD_INVOICE = "AWS_CLOUD_INVOICE"
    AWS_CLOUD_CREDIT_MEMO = "AWS_CLOUD_CREDIT_MEMO"
    AWS_MARKETPLACE_INVOICE = "AWS_MARKETPLACE_INVOICE"
    AWS_MARKETPLACE_CREDIT_MEMO = "AWS_MARKETPLACE_CREDIT_MEMO"
    AWS_REQUEST_FOR_PAYMENT = "AWS_REQUEST_FOR_PAYMENT"

    __str__ = str.__str__


EinvoiceDeliveryDocumentTypePurchaseOrderDataSourceOrStr: TypeAlias = Annotated[
    EinvoiceDeliveryDocumentTypePurchaseOrderDataSource | str,
    open_enum_validator(EinvoiceDeliveryDocumentTypePurchaseOrderDataSource),
]
