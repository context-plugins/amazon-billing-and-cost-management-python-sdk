from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.service_tax_code import ServiceTaxCodeOrStr


class MalaysiaAdditionalInfo(SdkBaseModel):
    service_tax_codes: Optional[list[ServiceTaxCodeOrStr]] = Field(default=UNSET, alias="serviceTaxCodes")
    """List of service tax codes for your TRN in Malaysia."""

    tax_information_number: Optional[str] = Field(default=UNSET, alias="taxInformationNumber")
    """The tax information number in Malaysia. For individual, you can specify the taxInformationNumber in
    MalaysiaAdditionalInfo with NRIC type, and a valid MyKad or NRIC number. For business resellers, you must specify a
    businessRegistrationNumber and taxInformationNumber in MalaysiaAdditionalInfo with a sales and service tax (SST)
    type and a valid SST number. For business resellers with service codes, you must specify businessRegistrationNumber,
    taxInformationNumber, and distinct serviceTaxCodes in MalaysiaAdditionalInfo with a SST type and valid sales and
    service tax (SST) number. By using this A"""

    business_registration_number: Optional[str] = Field(default=UNSET, alias="businessRegistrationNumber")
    """The tax registration number (TRN) in Malaysia. For individual, you can specify the taxInformationNumber in
    MalaysiaAdditionalInfo with NRIC type, and a valid MyKad or NRIC number. For business, you must specify a
    businessRegistrationNumber in MalaysiaAdditionalInfo with a TIN type and tax identification number. For business
    resellers, you must specify a businessRegistrationNumber and taxInformationNumber in MalaysiaAdditionalInfo with a
    sales and service tax (SST) type and a valid SST number. For business resellers with service codes, you must specify
    businessRegistrationNumber, taxInformation"""


class MalaysiaAdditionalInfoDict(TypedDict):
    service_tax_codes: NotRequired[list[ServiceTaxCodeOrStr]]
    tax_information_number: NotRequired[str]
    business_registration_number: NotRequired[str]
