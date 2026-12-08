from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OfferingClass(str, Enum):
    """Indicates whether you want a recommendation for standard or convertible reservations."""

    STANDARD = "STANDARD"
    CONVERTIBLE = "CONVERTIBLE"

    __str__ = str.__str__


OfferingClassOrStr: TypeAlias = Annotated[OfferingClass | str, open_enum_validator(OfferingClass)]
