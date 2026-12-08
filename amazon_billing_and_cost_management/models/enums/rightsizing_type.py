from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RightsizingType(str, Enum):
    """A recommendation to either terminate or modify the resource."""

    TERMINATE = "TERMINATE"
    MODIFY = "MODIFY"

    __str__ = str.__str__


RightsizingTypeOrStr: TypeAlias = Annotated[RightsizingType | str, open_enum_validator(RightsizingType)]
