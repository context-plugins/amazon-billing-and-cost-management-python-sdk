from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TestEnvPreferenceInput(SdkBaseModel):
    buyer_domain: Literal["NetworkID"] = Field(default="NetworkID", alias="BuyerDomain")
    """The domain identifier to use for the buyer in the test environment."""

    buyer_identifier: str = Field(alias="BuyerIdentifier")
    """The unique identifier to use for the buyer in the test environment."""

    supplier_domain: Literal["NetworkID"] = Field(default="NetworkID", alias="SupplierDomain")
    """The domain identifier to use for the supplier in the test environment."""

    supplier_identifier: str = Field(alias="SupplierIdentifier")
    """The unique identifier to use for the supplier in the test environment."""

    procurement_portal_shared_secret: Optional[str] = Field(default=UNSET, alias="ProcurementPortalSharedSecret")
    """The shared secret or authentication credential to use for secure communication in the test environment."""

    procurement_portal_instance_endpoint: Optional[str] = Field(
        default=UNSET, alias="ProcurementPortalInstanceEndpoint"
    )
    """The endpoint URL where e-invoices will be delivered in the test environment."""


class TestEnvPreferenceInputDict(TypedDict):
    buyer_domain: Literal["NetworkID"]
    buyer_identifier: str
    supplier_domain: Literal["NetworkID"]
    supplier_identifier: str
    procurement_portal_shared_secret: NotRequired[str]
    procurement_portal_instance_endpoint: NotRequired[str]
