from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact import Contact, ContactDict
from .einvoice_delivery_preference import EinvoiceDeliveryPreference, EinvoiceDeliveryPreferenceDict
from .enums.einvoice_delivery_preference_status_aws_cost_explorer_service_procurement_portal_preference_api import (
    EinvoiceDeliveryPreferenceStatusAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr,
)
from .enums.procurement_portal_name import ProcurementPortalNameOrStr
from .enums.purchase_order_retrieval_preference_status_aws_cost_explorer_service_procurement_portal_preference_api import (
    PurchaseOrderRetrievalPreferenceStatusAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr,
)
from .marketplace_punch_out_preference import MarketplacePunchOutPreference, MarketplacePunchOutPreferenceDict
from .procurement_portal_preference_selector import (
    ProcurementPortalPreferenceSelector,
    ProcurementPortalPreferenceSelectorDict,
)
from .test_env_preference import TestEnvPreference, TestEnvPreferenceDict


class ProcurementPortalPreference(SdkBaseModel):
    aws_account_id: str = Field(alias="AwsAccountId")
    """The Amazon Web Services account ID associated with this procurement portal preference."""

    procurement_portal_preference_arn: str = Field(alias="ProcurementPortalPreferenceArn")
    """The Amazon Resource Name (ARN) of the procurement portal preference."""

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
    """The shared secret or authentication credential used for secure communication with the procurement portal."""

    procurement_portal_instance_endpoint: Optional[str] = Field(
        default=UNSET, alias="ProcurementPortalInstanceEndpoint"
    )
    """The endpoint URL where e-invoices are delivered to the procurement portal."""

    purchase_order_retrieval_endpoint: Optional[str] = Field(default=UNSET, alias="PurchaseOrderRetrievalEndpoint")
    """The endpoint URL used for retrieving purchase orders from the procurement portal."""

    test_env_preference: Optional[TestEnvPreference] = Field(default=UNSET, alias="TestEnvPreference")
    einvoice_delivery_enabled: bool = Field(alias="EinvoiceDeliveryEnabled")
    """Indicates whether e-invoice delivery is enabled for this procurement portal preference."""

    einvoice_delivery_preference: Optional[EinvoiceDeliveryPreference] = Field(
        default=UNSET, alias="EinvoiceDeliveryPreference"
    )
    purchase_order_retrieval_enabled: bool = Field(alias="PurchaseOrderRetrievalEnabled")
    """Indicates whether purchase order retrieval is enabled for this procurement portal preference."""

    marketplace_punch_out_enabled: Optional[bool] = Field(default=UNSET, alias="MarketplacePunchOutEnabled")
    """Indicates whether Marketplace PunchOut is enabled for this procurement portal preference. Defaults to false."""

    marketplace_punch_out_preference: Optional[MarketplacePunchOutPreference] = Field(
        default=UNSET, alias="MarketplacePunchOutPreference"
    )
    contacts: Optional[list[Contact]] = Field(default=UNSET, alias="Contacts")
    """List of contact information for portal administrators and technical contacts."""

    einvoice_delivery_preference_status: Optional[
        EinvoiceDeliveryPreferenceStatusAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr
    ] = Field(default=UNSET, alias="EinvoiceDeliveryPreferenceStatus")
    """The current status of the e-invoice delivery preference."""

    einvoice_delivery_preference_status_reason: Optional[str] = Field(
        default=UNSET, alias="EinvoiceDeliveryPreferenceStatusReason"
    )
    """The reason for the current e-invoice delivery preference status."""

    purchase_order_retrieval_preference_status: Optional[
        PurchaseOrderRetrievalPreferenceStatusAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr
    ] = Field(default=UNSET, alias="PurchaseOrderRetrievalPreferenceStatus")
    """The current status of the purchase order retrieval preference."""

    purchase_order_retrieval_preference_status_reason: Optional[str] = Field(
        default=UNSET, alias="PurchaseOrderRetrievalPreferenceStatusReason"
    )
    """The reason for the current purchase order retrieval preference status."""

    version: int = Field(alias="Version")
    """The version number of the procurement portal preference configuration."""

    create_date: str = Field(alias="CreateDate")
    """The date and time when the procurement portal preference was created."""

    last_update_date: str = Field(alias="LastUpdateDate")
    """The date and time when the procurement portal preference was last updated."""


class ProcurementPortalPreferenceDict(TypedDict):
    aws_account_id: str
    procurement_portal_preference_arn: str
    procurement_portal_name: ProcurementPortalNameOrStr
    buyer_domain: Literal["NetworkID"]
    buyer_identifier: str
    supplier_domain: Literal["NetworkID"]
    supplier_identifier: str
    selector: NotRequired[ProcurementPortalPreferenceSelectorDict]
    procurement_portal_shared_secret: NotRequired[str]
    procurement_portal_instance_endpoint: NotRequired[str]
    purchase_order_retrieval_endpoint: NotRequired[str]
    test_env_preference: NotRequired[TestEnvPreferenceDict]
    einvoice_delivery_enabled: bool
    einvoice_delivery_preference: NotRequired[EinvoiceDeliveryPreferenceDict]
    purchase_order_retrieval_enabled: bool
    marketplace_punch_out_enabled: NotRequired[bool]
    marketplace_punch_out_preference: NotRequired[MarketplacePunchOutPreferenceDict]
    contacts: NotRequired[list[ContactDict]]
    einvoice_delivery_preference_status: NotRequired[
        EinvoiceDeliveryPreferenceStatusAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr
    ]
    einvoice_delivery_preference_status_reason: NotRequired[str]
    purchase_order_retrieval_preference_status: NotRequired[
        PurchaseOrderRetrievalPreferenceStatusAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr
    ]
    purchase_order_retrieval_preference_status_reason: NotRequired[str]
    version: int
    create_date: str
    last_update_date: str
