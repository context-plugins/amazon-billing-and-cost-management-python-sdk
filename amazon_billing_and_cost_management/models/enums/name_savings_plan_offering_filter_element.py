from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameSavingsPlanOfferingFilterElement(str, Enum):
    """The filter name."""

    REGION = "region"
    INSTANCE_FAMILY = "instanceFamily"

    __str__ = str.__str__


NameSavingsPlanOfferingFilterElementOrStr: TypeAlias = Annotated[
    NameSavingsPlanOfferingFilterElement | str, open_enum_validator(NameSavingsPlanOfferingFilterElement)
]
