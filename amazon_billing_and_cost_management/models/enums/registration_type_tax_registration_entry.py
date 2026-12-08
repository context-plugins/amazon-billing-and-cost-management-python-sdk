from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegistrationTypeTaxRegistrationEntry(str, Enum):
    """Your tax registration type. This can be either VAT or GST."""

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


RegistrationTypeTaxRegistrationEntryOrStr: TypeAlias = Annotated[
    RegistrationTypeTaxRegistrationEntry | str, open_enum_validator(RegistrationTypeTaxRegistrationEntry)
]
