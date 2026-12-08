from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TestEnvPreference(SdkBaseModel):
    buyer_domain: Literal["NetworkID"] = Field(default="NetworkID", alias="BuyerDomain")
    """The domain identifier for the buyer in the test environment of the procurement portal."""

    buyer_identifier: str = Field(alias="BuyerIdentifier")
    """The unique identifier for the buyer in the test environment of the procurement portal."""

    supplier_domain: Literal["NetworkID"] = Field(default="NetworkID", alias="SupplierDomain")
    """The domain identifier for the supplier in the test environment of the procurement portal."""

    supplier_identifier: str = Field(alias="SupplierIdentifier")
    """The unique identifier for the supplier in the test environment of the procurement portal."""

    procurement_portal_shared_secret: Optional[str] = Field(default=UNSET, alias="ProcurementPortalSharedSecret")
    """The shared secret or authentication credential used for secure communication with the test environment."""

    procurement_portal_instance_endpoint: Optional[str] = Field(
        default=UNSET, alias="ProcurementPortalInstanceEndpoint"
    )
    """The endpoint URL where e-invoices are delivered in the test environment."""

    purchase_order_retrieval_endpoint: Optional[str] = Field(default=UNSET, alias="PurchaseOrderRetrievalEndpoint")
    """The endpoint URL used for retrieving purchase orders in the test environment."""


class TestEnvPreferenceDict(TypedDict):
    buyer_domain: Literal["NetworkID"]
    buyer_identifier: str
    supplier_domain: Literal["NetworkID"]
    supplier_identifier: str
    procurement_portal_shared_secret: NotRequired[str]
    procurement_portal_instance_endpoint: NotRequired[str]
    purchase_order_retrieval_endpoint: NotRequired[str]
