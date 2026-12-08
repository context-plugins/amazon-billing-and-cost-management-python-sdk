from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaxRegistrationNumberType(str, Enum):
    """The tax registration number type. The value can be TaxRegistrationNumber or LocalRegistrationNumber."""

    TAX_REGISTRATION_NUMBER = "TaxRegistrationNumber"
    LOCAL_REGISTRATION_NUMBER = "LocalRegistrationNumber"

    __str__ = str.__str__


TaxRegistrationNumberTypeOrStr: TypeAlias = Annotated[
    TaxRegistrationNumberType | str, open_enum_validator(TaxRegistrationNumberType)
]
