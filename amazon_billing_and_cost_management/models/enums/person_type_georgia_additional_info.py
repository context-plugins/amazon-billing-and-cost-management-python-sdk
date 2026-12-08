from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PersonTypeGeorgiaAdditionalInfo(str, Enum):
    """The legal person or physical person assigned to this TRN in Georgia."""

    LEGAL_PERSON = "Legal Person"
    PHYSICAL_PERSON = "Physical Person"
    BUSINESS = "Business"

    __str__ = str.__str__


PersonTypeGeorgiaAdditionalInfoOrStr: TypeAlias = Annotated[
    PersonTypeGeorgiaAdditionalInfo | str, open_enum_validator(PersonTypeGeorgiaAdditionalInfo)
]
