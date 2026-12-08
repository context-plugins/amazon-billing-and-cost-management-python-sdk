from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact import Contact, ContactDict
from .einvoice_delivery_preference import EinvoiceDeliveryPreference, EinvoiceDeliveryPreferenceDict
from .enums.procurement_portal_name import ProcurementPortalNameOrStr
from .invoicing_resource_tag import InvoicingResourceTag, InvoicingResourceTagDict
from .marketplace_punch_out_preference import MarketplacePunchOutPreference, MarketplacePunchOutPreferenceDict
from .procurement_portal_preference_selector import (
    ProcurementPortalPreferenceSelector,
    ProcurementPortalPreferenceSelectorDict,
)
from .test_env_preference_input import TestEnvPreferenceInput, TestEnvPreferenceInputDict


class CreateProcurementPortalPreferenceRequest(SdkBaseModel):
    procurement_portal_name: ProcurementPortalNameOrStr = Field(alias="ProcurementPortalName")
    """The name of the procurement portal."""

    buyer_domain: Literal["NetworkID"] = Field(default="NetworkID", alias="BuyerDomain")
    """The domain identifier for the buyer in the procurement portal."""

    buyer_identifier: str = Field(alias="BuyerIdentifier")
    """The unique identifier for the buyer in the procurement portal."""

    supplier_domain: Literal["NetworkID"] = Field(default="NetworkID", alias="SupplierDomain")
    """The domain identifier for the supplier in the procurement portal."""

    supplier_identifier: str = Field(alias="SupplierIdentifier")
    """The unique identifier for the supplier in the procurement portal."""

    selector: Optional[ProcurementPortalPreferenceSelector] = Field(default=UNSET, alias="Selector")
    procurement_portal_shared_secret: Optional[str] = Field(default=UNSET, alias="ProcurementPortalSharedSecret")
    """The shared secret or authentication credential used to establish secure communication with the procurement
    portal. This value must be encrypted at rest."""

    procurement_portal_instance_endpoint: Optional[str] = Field(
        default=UNSET, alias="ProcurementPortalInstanceEndpoint"
    )
    """The endpoint URL where e-invoices will be delivered to the procurement portal. Must be a valid HTTPS URL."""

    test_env_preference: Optional[TestEnvPreferenceInput] = Field(default=UNSET, alias="TestEnvPreference")
    einvoice_delivery_enabled: bool = Field(alias="EinvoiceDeliveryEnabled")
    """Indicates whether e-invoice delivery is enabled for this procurement portal preference. Set to true to enable
    e-invoice delivery, false to disable."""

    einvoice_delivery_preference: Optional[EinvoiceDeliveryPreference] = Field(
        default=UNSET, alias="EinvoiceDeliveryPreference"
    )
    purchase_order_retrieval_enabled: bool = Field(alias="PurchaseOrderRetrievalEnabled")
    """Indicates whether purchase order retrieval is enabled for this procurement portal preference. Set to true to
    enable PO retrieval, false to disable."""

    marketplace_punch_out_enabled: Optional[bool] = Field(default=UNSET, alias="MarketplacePunchOutEnabled")
    """Defaults to false if not provided."""

    marketplace_punch_out_preference: Optional[MarketplacePunchOutPreference] = Field(
        default=UNSET, alias="MarketplacePunchOutPreference"
    )
    contacts: list[Contact] = Field(alias="Contacts")
    """List of contact information for portal administrators and technical contacts responsible for the e-invoice
    integration."""

    resource_tags: Optional[list[InvoicingResourceTag]] = Field(default=UNSET, alias="ResourceTags")
    """The tags to apply to this procurement portal preference resource. Each tag consists of a key and an optional
    value."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure idempotency of the request."""


class CreateProcurementPortalPreferenceRequestDict(TypedDict):
    procurement_portal_name: ProcurementPortalNameOrStr
    buyer_domain: Literal["NetworkID"]
    buyer_identifier: str
    supplier_domain: Literal["NetworkID"]
    supplier_identifier: str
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
    resource_tags: NotRequired[list[InvoicingResourceTagDict]]
    client_token: NotRequired[str]
