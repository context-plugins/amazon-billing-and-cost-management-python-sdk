from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.tax_registration_number_type import TaxRegistrationNumberTypeOrStr


class RomaniaAdditionalInfo(SdkBaseModel):
    tax_registration_number_type: TaxRegistrationNumberTypeOrStr = Field(alias="taxRegistrationNumberType")
    """The tax registration number type. The value can be TaxRegistrationNumber or LocalRegistrationNumber."""


class RomaniaAdditionalInfoDict(TypedDict):
    tax_registration_number_type: TaxRegistrationNumberTypeOrStr
