from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connection_testing_method import ConnectionTestingMethodOrStr
from .enums.einvoice_delivery_attachment_type import EinvoiceDeliveryAttachmentTypeOrStr
from .enums.einvoice_delivery_document_type import EinvoiceDeliveryDocumentTypeOrStr
from .purchase_order_data_source import PurchaseOrderDataSource, PurchaseOrderDataSourceDict


class EinvoiceDeliveryPreference(SdkBaseModel):
    einvoice_delivery_document_types: list[EinvoiceDeliveryDocumentTypeOrStr] = Field(
        alias="EinvoiceDeliveryDocumentTypes"
    )
    """The types of e-invoice documents to be delivered."""

    einvoice_delivery_attachment_types: Optional[list[EinvoiceDeliveryAttachmentTypeOrStr]] = Field(
        default=UNSET, alias="EinvoiceDeliveryAttachmentTypes"
    )
    """The types of attachments to include with the e-invoice delivery."""

    protocol: Literal["CXML"] = Field(default="CXML", alias="Protocol")
    """The communication protocol to use for e-invoice delivery."""

    purchase_order_data_sources: list[PurchaseOrderDataSource] = Field(alias="PurchaseOrderDataSources")
    """The sources of purchase order data to use for e-invoice generation and delivery."""

    connection_testing_method: ConnectionTestingMethodOrStr = Field(alias="ConnectionTestingMethod")
    """The method to use for testing the connection to the procurement portal."""

    einvoice_delivery_activation_date: str = Field(alias="EinvoiceDeliveryActivationDate")
    """The date when e-invoice delivery should be activated for this preference."""


class EinvoiceDeliveryPreferenceDict(TypedDict):
    einvoice_delivery_document_types: list[EinvoiceDeliveryDocumentTypeOrStr]
    einvoice_delivery_attachment_types: NotRequired[list[EinvoiceDeliveryAttachmentTypeOrStr]]
    protocol: Literal["CXML"]
    purchase_order_data_sources: list[PurchaseOrderDataSourceDict]
    connection_testing_method: ConnectionTestingMethodOrStr
    einvoice_delivery_activation_date: str
