from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegistrationTypeTaxRegistration(str, Enum):
    """Type of your tax registration."""

    VAT = "VAT"
    GST = "GST"
    CPF = "CPF"
    CNPJ = "CNPJ"
    SST = "SST"
    TIN = "TIN"
    NRIC = "NRIC"
    PAN = "PAN"
    NIP = "NIP"
    CUIT = "CUIT"
    CDI = "CDI"
    RUT = "RUT"
    NIE = "NIE"
    CI = "CI"

    __str__ = str.__str__


RegistrationTypeTaxRegistrationOrStr: TypeAlias = Annotated[
    RegistrationTypeTaxRegistration | str, open_enum_validator(RegistrationTypeTaxRegistration)
]
