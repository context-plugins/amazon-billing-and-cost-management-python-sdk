from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.einvoice_delivery_document_type_purchase_order_data_source import (
    EinvoiceDeliveryDocumentTypePurchaseOrderDataSourceOrStr,
)
from .enums.purchase_order_data_source_type import PurchaseOrderDataSourceTypeOrStr


class PurchaseOrderDataSource(SdkBaseModel):
    einvoice_delivery_document_type: Optional[EinvoiceDeliveryDocumentTypePurchaseOrderDataSourceOrStr] = Field(
        default=UNSET, alias="EinvoiceDeliveryDocumentType"
    )
    """The type of e-invoice document that requires purchase order data."""

    purchase_order_data_source_type: Optional[PurchaseOrderDataSourceTypeOrStr] = Field(
        default=UNSET, alias="PurchaseOrderDataSourceType"
    )
    """The type of source for purchase order data."""


class PurchaseOrderDataSourceDict(TypedDict):
    einvoice_delivery_document_type: NotRequired[EinvoiceDeliveryDocumentTypePurchaseOrderDataSourceOrStr]
    purchase_order_data_source_type: NotRequired[PurchaseOrderDataSourceTypeOrStr]
