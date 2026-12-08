from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PersonType(str, Enum):
    """The legal person or physical person assigned to this TRN in Kenya."""

    LEGAL_PERSON = "Legal Person"
    PHYSICAL_PERSON = "Physical Person"
    BUSINESS = "Business"

    __str__ = str.__str__


PersonTypeOrStr: TypeAlias = Annotated[PersonType | str, open_enum_validator(PersonType)]
