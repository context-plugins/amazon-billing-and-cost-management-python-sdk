from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.einvoice_delivery_preference_status_procurement_portal_preference_summary import (
    EinvoiceDeliveryPreferenceStatusProcurementPortalPreferenceSummaryOrStr,
)
from .enums.procurement_portal_name import ProcurementPortalNameOrStr
from .enums.purchase_order_retrieval_preference_status_procurement_portal_preference_summary import (
    PurchaseOrderRetrievalPreferenceStatusProcurementPortalPreferenceSummaryOrStr,
)
from .procurement_portal_preference_selector import (
    ProcurementPortalPreferenceSelector,
    ProcurementPortalPreferenceSelectorDict,
)


class ProcurementPortalPreferenceSummary(SdkBaseModel):
    aws_account_id: str = Field(alias="AwsAccountId")
    """The Amazon Web Services account ID associated with this procurement portal preference summary."""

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
    einvoice_delivery_enabled: bool = Field(alias="EinvoiceDeliveryEnabled")
    """Indicates whether e-invoice delivery is enabled for this procurement portal preference."""

    purchase_order_retrieval_enabled: bool = Field(alias="PurchaseOrderRetrievalEnabled")
    """Indicates whether purchase order retrieval is enabled for this procurement portal preference."""

    marketplace_punch_out_enabled: Optional[bool] = Field(default=UNSET, alias="MarketplacePunchOutEnabled")
    """Indicates whether Marketplace PunchOut is enabled for this procurement portal preference. Defaults to false."""

    einvoice_delivery_preference_status: Optional[
        EinvoiceDeliveryPreferenceStatusProcurementPortalPreferenceSummaryOrStr
    ] = Field(default=UNSET, alias="EinvoiceDeliveryPreferenceStatus")
    """The current status of the e-invoice delivery preference in this summary."""

    einvoice_delivery_preference_status_reason: Optional[str] = Field(
        default=UNSET, alias="EinvoiceDeliveryPreferenceStatusReason"
    )
    """The reason for the current e-invoice delivery preference status in this summary."""

    purchase_order_retrieval_preference_status: Optional[
        PurchaseOrderRetrievalPreferenceStatusProcurementPortalPreferenceSummaryOrStr
    ] = Field(default=UNSET, alias="PurchaseOrderRetrievalPreferenceStatus")
    """The current status of the purchase order retrieval preference in this summary."""

    purchase_order_retrieval_preference_status_reason: Optional[str] = Field(
        default=UNSET, alias="PurchaseOrderRetrievalPreferenceStatusReason"
    )
    """The reason for the current purchase order retrieval preference status in this summary."""

    version: int = Field(alias="Version")
    """The version number of the procurement portal preference configuration in this summary."""

    create_date: str = Field(alias="CreateDate")
    """The date and time when the procurement portal preference was created."""

    last_update_date: str = Field(alias="LastUpdateDate")
    """The date and time when the procurement portal preference was last updated."""


class ProcurementPortalPreferenceSummaryDict(TypedDict):
    aws_account_id: str
    procurement_portal_preference_arn: str
    procurement_portal_name: ProcurementPortalNameOrStr
    buyer_domain: Literal["NetworkID"]
    buyer_identifier: str
    supplier_domain: Literal["NetworkID"]
    supplier_identifier: str
    selector: NotRequired[ProcurementPortalPreferenceSelectorDict]
    einvoice_delivery_enabled: bool
    purchase_order_retrieval_enabled: bool
    marketplace_punch_out_enabled: NotRequired[bool]
    einvoice_delivery_preference_status: NotRequired[
        EinvoiceDeliveryPreferenceStatusProcurementPortalPreferenceSummaryOrStr
    ]
    einvoice_delivery_preference_status_reason: NotRequired[str]
    purchase_order_retrieval_preference_status: NotRequired[
        PurchaseOrderRetrievalPreferenceStatusProcurementPortalPreferenceSummaryOrStr
    ]
    purchase_order_retrieval_preference_status_reason: NotRequired[str]
    version: int
    create_date: str
    last_update_date: str
