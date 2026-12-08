from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegistrationType(str, Enum):
    """The type of your tax registration. This can be either VAT or GST."""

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


RegistrationTypeOrStr: TypeAlias = Annotated[RegistrationType | str, open_enum_validator(RegistrationType)]
