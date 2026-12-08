from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tax_registration_number_type_poland_additional_info import (
    TaxRegistrationNumberTypePolandAdditionalInfoOrStr,
)


class PolandAdditionalInfo(SdkBaseModel):
    individual_registration_number: Optional[str] = Field(default=UNSET, alias="individualRegistrationNumber")
    """The individual tax registration number (NIP). Individual NIP is valid for other taxes excluding VAT purposes."""

    is_group_vat_enabled: Optional[bool] = Field(default=UNSET, alias="isGroupVatEnabled")
    """True if your business is a member of a VAT group with a NIP active for VAT purposes. Otherwise, this is false."""

    tax_registration_number_type: Optional[TaxRegistrationNumberTypePolandAdditionalInfoOrStr] = Field(
        default=UNSET, alias="taxRegistrationNumberType"
    )
    """The tax registration number type. Valid values are EUTaxRegistrationNumber, LocalTaxRegistrationNumber, or
    LocalRegistrationNumber."""


class PolandAdditionalInfoDict(TypedDict):
    individual_registration_number: NotRequired[str]
    is_group_vat_enabled: NotRequired[bool]
    tax_registration_number_type: NotRequired[TaxRegistrationNumberTypePolandAdditionalInfoOrStr]
