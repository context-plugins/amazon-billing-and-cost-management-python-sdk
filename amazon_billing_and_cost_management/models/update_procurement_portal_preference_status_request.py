from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.einvoice_delivery_preference_status import EinvoiceDeliveryPreferenceStatusOrStr
from .enums.purchase_order_retrieval_preference_status import PurchaseOrderRetrievalPreferenceStatusOrStr


class UpdateProcurementPortalPreferenceStatusRequest(SdkBaseModel):
    procurement_portal_preference_arn: str = Field(alias="ProcurementPortalPreferenceArn")
    """The Amazon Resource Name (ARN) of the procurement portal preference to update."""

    einvoice_delivery_preference_status: Optional[EinvoiceDeliveryPreferenceStatusOrStr] = Field(
        default=UNSET, alias="EinvoiceDeliveryPreferenceStatus"
    )
    """The updated status of the e-invoice delivery preference."""

    einvoice_delivery_preference_status_reason: Optional[str] = Field(
        default=UNSET, alias="EinvoiceDeliveryPreferenceStatusReason"
    )
    """The reason for the e-invoice delivery preference status update, providing context for the change."""

    purchase_order_retrieval_preference_status: Optional[PurchaseOrderRetrievalPreferenceStatusOrStr] = Field(
        default=UNSET, alias="PurchaseOrderRetrievalPreferenceStatus"
    )
    """The updated status of the purchase order retrieval preference."""

    purchase_order_retrieval_preference_status_reason: Optional[str] = Field(
        default=UNSET, alias="PurchaseOrderRetrievalPreferenceStatusReason"
    )
    """The reason for the purchase order retrieval preference status update, providing context for the change."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure idempotency of the request."""


class UpdateProcurementPortalPreferenceStatusRequestDict(TypedDict):
    procurement_portal_preference_arn: str
    einvoice_delivery_preference_status: NotRequired[EinvoiceDeliveryPreferenceStatusOrStr]
    einvoice_delivery_preference_status_reason: NotRequired[str]
    purchase_order_retrieval_preference_status: NotRequired[PurchaseOrderRetrievalPreferenceStatusOrStr]
    purchase_order_retrieval_preference_status_reason: NotRequired[str]
    client_token: NotRequired[str]
