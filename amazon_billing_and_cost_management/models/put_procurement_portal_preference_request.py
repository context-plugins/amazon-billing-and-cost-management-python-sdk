from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact import Contact, ContactDict
from .einvoice_delivery_preference import EinvoiceDeliveryPreference, EinvoiceDeliveryPreferenceDict
from .marketplace_punch_out_preference import MarketplacePunchOutPreference, MarketplacePunchOutPreferenceDict
from .procurement_portal_preference_selector import (
    ProcurementPortalPreferenceSelector,
    ProcurementPortalPreferenceSelectorDict,
)
from .test_env_preference_input import TestEnvPreferenceInput, TestEnvPreferenceInputDict


class PutProcurementPortalPreferenceRequest(SdkBaseModel):
    procurement_portal_preference_arn: str = Field(alias="ProcurementPortalPreferenceArn")
    """The Amazon Resource Name (ARN) of the procurement portal preference to update."""

    selector: Optional[ProcurementPortalPreferenceSelector] = Field(default=UNSET, alias="Selector")
    procurement_portal_shared_secret: Optional[str] = Field(default=UNSET, alias="ProcurementPortalSharedSecret")
    """The updated shared secret or authentication credential for the procurement portal. This value must be encrypted
    at rest."""

    procurement_portal_instance_endpoint: Optional[str] = Field(
        default=UNSET, alias="ProcurementPortalInstanceEndpoint"
    )
    """The updated endpoint URL where e-invoices will be delivered to the procurement portal. Must be a valid HTTPS
    URL."""

    test_env_preference: Optional[TestEnvPreferenceInput] = Field(default=UNSET, alias="TestEnvPreference")
    einvoice_delivery_enabled: bool = Field(alias="EinvoiceDeliveryEnabled")
    """Updated flag indicating whether e-invoice delivery is enabled for this procurement portal preference."""

    einvoice_delivery_preference: Optional[EinvoiceDeliveryPreference] = Field(
        default=UNSET, alias="EinvoiceDeliveryPreference"
    )
    purchase_order_retrieval_enabled: bool = Field(alias="PurchaseOrderRetrievalEnabled")
    """Updated flag indicating whether purchase order retrieval is enabled for this procurement portal preference."""

    marketplace_punch_out_enabled: Optional[bool] = Field(default=UNSET, alias="MarketplacePunchOutEnabled")
    """Whether Marketplace PunchOut is enabled for this connection. Defaults to false if not provided."""

    marketplace_punch_out_preference: Optional[MarketplacePunchOutPreference] = Field(
        default=UNSET, alias="MarketplacePunchOutPreference"
    )
    contacts: list[Contact] = Field(alias="Contacts")
    """Updated list of contact information for portal administrators and technical contacts."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure idempotency of the request."""


class PutProcurementPortalPreferenceRequestDict(TypedDict):
    procurement_portal_preference_arn: str
    selector: NotRequired[ProcurementPortalPreferenceSelectorDict]
    procurement_portal_shared_secret: NotRequired[str]
    procurement_portal_instance_endpoint: NotRequired[str]
    test_env_preference: NotRequired[TestEnvPreferenceInputDict]
    einvoice_delivery_enabled: bool
    einvoice_delivery_preference: NotRequired[EinvoiceDeliveryPreferenceDict]
    purchase_order_retrieval_enabled: bool
    marketplace_punch_out_enabled: NotRequired[bool]
    marketplace_punch_out_preference: NotRequired[MarketplacePunchOutPreferenceDict]
    contacts: list[ContactDict]
    client_token: NotRequired[str]
