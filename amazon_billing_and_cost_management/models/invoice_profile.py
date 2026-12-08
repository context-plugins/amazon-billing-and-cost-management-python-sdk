from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .receiver_address import ReceiverAddress, ReceiverAddressDict


class InvoiceProfile(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The account ID the invoice profile is generated for."""

    receiver_name: Optional[str] = Field(default=UNSET, alias="ReceiverName")
    """The name of the person receiving the invoice profile."""

    receiver_address: Optional[ReceiverAddress] = Field(default=UNSET, alias="ReceiverAddress")
    receiver_email: Optional[str] = Field(default=UNSET, alias="ReceiverEmail")
    """The email address for the invoice profile receiver."""

    issuer: Optional[str] = Field(default=UNSET, alias="Issuer")
    """This specifies the issuing entity of the invoice."""

    tax_registration_number: Optional[str] = Field(default=UNSET, alias="TaxRegistrationNumber")
    """Your Tax Registration Number (TRN) information."""


class InvoiceProfileDict(TypedDict):
    account_id: NotRequired[str]
    receiver_name: NotRequired[str]
    receiver_address: NotRequired[ReceiverAddressDict]
    receiver_email: NotRequired[str]
    issuer: NotRequired[str]
    tax_registration_number: NotRequired[str]
