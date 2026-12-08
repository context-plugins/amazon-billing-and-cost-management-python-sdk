from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tax_registration_number_type_saudi_arabia_additional_info import (
    TaxRegistrationNumberTypeSaudiArabiaAdditionalInfoOrStr,
)


class SaudiArabiaAdditionalInfo(SdkBaseModel):
    tax_registration_number_type: Optional[TaxRegistrationNumberTypeSaudiArabiaAdditionalInfoOrStr] = Field(
        default=UNSET, alias="taxRegistrationNumberType"
    )
    """The tax registration number type."""


class SaudiArabiaAdditionalInfoDict(TypedDict):
    tax_registration_number_type: NotRequired[TaxRegistrationNumberTypeSaudiArabiaAdditionalInfoOrStr]
