from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_info_request import AdditionalInfoRequest, AdditionalInfoRequestDict
from .address import Address, AddressDict
from .enums.registration_type_tax_registration_entry import RegistrationTypeTaxRegistrationEntryOrStr
from .enums.sector import SectorOrStr
from .verification_details import VerificationDetails, VerificationDetailsDict


class TaxRegistrationEntry(SdkBaseModel):
    registration_id: str = Field(alias="registrationId")
    """Your tax registration unique identifier."""

    registration_type: RegistrationTypeTaxRegistrationEntryOrStr = Field(alias="registrationType")
    """Your tax registration type. This can be either VAT or GST."""

    legal_name: Optional[str] = Field(default=UNSET, alias="legalName")
    """The legal name associated with your TRN. If you're setting a TRN in Brazil, you don't need to specify the legal
    name. For TRNs in other countries, you must specify the legal name."""

    legal_address: Optional[Address] = Field(default=UNSET, alias="legalAddress")
    sector: Optional[SectorOrStr] = UNSET
    """The industry that describes your business. For business-to-business (B2B) customers, specify Business. For
    business-to-consumer (B2C) customers, specify Individual. For business-to-government (B2G), specify Government.Note
    that certain values may not applicable for the request country. Please refer to country specific information in API
    document."""

    additional_tax_information: Optional[AdditionalInfoRequest] = Field(default=UNSET, alias="additionalTaxInformation")
    verification_details: Optional[VerificationDetails] = Field(default=UNSET, alias="verificationDetails")
    certified_email_id: Optional[str] = Field(default=UNSET, alias="certifiedEmailId")
    """The email address to receive VAT invoices."""


class TaxRegistrationEntryDict(TypedDict):
    registration_id: str
    registration_type: RegistrationTypeTaxRegistrationEntryOrStr
    legal_name: NotRequired[str]
    legal_address: NotRequired[AddressDict]
    sector: NotRequired[SectorOrStr]
    additional_tax_information: NotRequired[AdditionalInfoRequestDict]
    verification_details: NotRequired[VerificationDetailsDict]
    certified_email_id: NotRequired[str]
