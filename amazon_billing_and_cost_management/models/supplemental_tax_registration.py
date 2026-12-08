from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .address import Address, AddressDict
from .enums.status_supplemental_tax_registration import StatusSupplementalTaxRegistrationOrStr


class SupplementalTaxRegistration(SdkBaseModel):
    registration_id: str = Field(alias="registrationId")
    """The supplemental TRN unique identifier."""

    registration_type: Literal["VAT"] = Field(default="VAT", alias="registrationType")
    """Type of supplemental TRN. Currently, this can only be VAT."""

    legal_name: str = Field(alias="legalName")
    """The legal name associated with your TRN registration."""

    address: Address
    authority_id: str = Field(alias="authorityId")
    """Unique authority ID for the supplemental TRN."""

    status: StatusSupplementalTaxRegistrationOrStr
    """The status of your TRN."""


class SupplementalTaxRegistrationDict(TypedDict):
    registration_id: str
    registration_type: Literal["VAT"]
    legal_name: str
    address: AddressDict
    authority_id: str
    status: StatusSupplementalTaxRegistrationOrStr
