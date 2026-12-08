from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .address import Address, AddressDict


class SupplementalTaxRegistrationEntry(SdkBaseModel):
    registration_id: str = Field(alias="registrationId")
    """The supplemental TRN unique identifier."""

    registration_type: Literal["VAT"] = Field(default="VAT", alias="registrationType")
    """Type of supplemental TRN. Currently, this can only be VAT."""

    legal_name: str = Field(alias="legalName")
    """The legal name associated with your TRN registration."""

    address: Address


class SupplementalTaxRegistrationEntryDict(TypedDict):
    registration_id: str
    registration_type: Literal["VAT"]
    legal_name: str
    address: AddressDict
