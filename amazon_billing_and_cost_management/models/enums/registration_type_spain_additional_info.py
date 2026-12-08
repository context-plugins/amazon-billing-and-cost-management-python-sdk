from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegistrationTypeSpainAdditionalInfo(str, Enum):
    """The registration type in Spain."""

    INTRA_EU = "Intra-EU"
    LOCAL = "Local"

    __str__ = str.__str__


RegistrationTypeSpainAdditionalInfoOrStr: TypeAlias = Annotated[
    RegistrationTypeSpainAdditionalInfo | str, open_enum_validator(RegistrationTypeSpainAdditionalInfo)
]
