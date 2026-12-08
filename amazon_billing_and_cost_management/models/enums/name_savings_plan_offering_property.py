from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameSavingsPlanOfferingProperty(str, Enum):
    """The property name."""

    REGION = "region"
    INSTANCE_FAMILY = "instanceFamily"

    __str__ = str.__str__


NameSavingsPlanOfferingPropertyOrStr: TypeAlias = Annotated[
    NameSavingsPlanOfferingProperty | str, open_enum_validator(NameSavingsPlanOfferingProperty)
]
