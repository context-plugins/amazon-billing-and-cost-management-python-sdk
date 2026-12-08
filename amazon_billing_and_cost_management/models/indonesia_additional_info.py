from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tax_registration_number_type_indonesia_additional_info import (
    TaxRegistrationNumberTypeIndonesiaAdditionalInfoOrStr,
)


class IndonesiaAdditionalInfo(SdkBaseModel):
    tax_registration_number_type: Optional[TaxRegistrationNumberTypeIndonesiaAdditionalInfoOrStr] = Field(
        default=UNSET, alias="taxRegistrationNumberType"
    )
    """The tax registration number type."""

    ppn_exception_designation_code: Optional[str] = Field(default=UNSET, alias="ppnExceptionDesignationCode")
    """Exception code if you are designated by Directorate General of Taxation (DGT) as a VAT collector, non-collected
    VAT, or VAT-exempt customer."""

    decision_number: Optional[str] = Field(default=UNSET, alias="decisionNumber")
    """VAT-exempt customers have a Directorate General of Taxation (DGT) exemption letter or certificate (Surat
    Keterangan Bebas) decision number. Non-collected VAT have a DGT letter or certificate (Surat Keterangan Tidak
    Dipungut)."""


class IndonesiaAdditionalInfoDict(TypedDict):
    tax_registration_number_type: NotRequired[TaxRegistrationNumberTypeIndonesiaAdditionalInfoOrStr]
    ppn_exception_designation_code: NotRequired[str]
    decision_number: NotRequired[str]
