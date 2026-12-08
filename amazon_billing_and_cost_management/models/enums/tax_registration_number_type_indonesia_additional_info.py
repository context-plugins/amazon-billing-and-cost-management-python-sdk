from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaxRegistrationNumberTypeIndonesiaAdditionalInfo(str, Enum):
    """The tax registration number type."""

    NIK = "NIK"
    PASSPORT_NUMBER = "PassportNumber"
    NPWP = "NPWP"
    NITKU = "NITKU"

    __str__ = str.__str__


TaxRegistrationNumberTypeIndonesiaAdditionalInfoOrStr: TypeAlias = Annotated[
    TaxRegistrationNumberTypeIndonesiaAdditionalInfo | str,
    open_enum_validator(TaxRegistrationNumberTypeIndonesiaAdditionalInfo),
]
