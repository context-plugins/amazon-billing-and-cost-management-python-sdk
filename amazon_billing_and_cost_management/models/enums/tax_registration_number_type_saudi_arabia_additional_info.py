from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaxRegistrationNumberTypeSaudiArabiaAdditionalInfo(str, Enum):
    """The tax registration number type."""

    TAX_REGISTRATION_NUMBER = "TaxRegistrationNumber"
    TAX_IDENTIFICATION_NUMBER = "TaxIdentificationNumber"
    COMMERCIAL_REGISTRATION_NUMBER = "CommercialRegistrationNumber"

    __str__ = str.__str__


TaxRegistrationNumberTypeSaudiArabiaAdditionalInfoOrStr: TypeAlias = Annotated[
    TaxRegistrationNumberTypeSaudiArabiaAdditionalInfo | str,
    open_enum_validator(TaxRegistrationNumberTypeSaudiArabiaAdditionalInfo),
]
