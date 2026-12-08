from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tax_registration_number_type_uzbekistan_additional_info import (
    TaxRegistrationNumberTypeUzbekistanAdditionalInfoOrStr,
)


class UzbekistanAdditionalInfo(SdkBaseModel):
    tax_registration_number_type: Optional[TaxRegistrationNumberTypeUzbekistanAdditionalInfoOrStr] = Field(
        default=UNSET, alias="taxRegistrationNumberType"
    )
    """The tax registration number type. The tax registration number type valid values are Business and Individual."""

    vat_registration_number: Optional[str] = Field(default=UNSET, alias="vatRegistrationNumber")
    """The unique 12-digit number issued to identify VAT-registered identities in Uzbekistan."""


class UzbekistanAdditionalInfoDict(TypedDict):
    tax_registration_number_type: NotRequired[TaxRegistrationNumberTypeUzbekistanAdditionalInfoOrStr]
    vat_registration_number: NotRequired[str]
