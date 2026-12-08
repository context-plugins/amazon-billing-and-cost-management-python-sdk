from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaxRegistrationNumberTypePolandAdditionalInfo(str, Enum):
    """The tax registration number type. Valid values are EUTaxRegistrationNumber, LocalTaxRegistrationNumber, or
    LocalRegistrationNumber."""

    EU_TAX_REGISTRATION_NUMBER = "EUTaxRegistrationNumber"
    LOCAL_TAX_REGISTRATION_NUMBER = "LocalTaxRegistrationNumber"
    LOCAL_REGISTRATION_NUMBER = "LocalRegistrationNumber"

    __str__ = str.__str__


TaxRegistrationNumberTypePolandAdditionalInfoOrStr: TypeAlias = Annotated[
    TaxRegistrationNumberTypePolandAdditionalInfo | str,
    open_enum_validator(TaxRegistrationNumberTypePolandAdditionalInfo),
]
