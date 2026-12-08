from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionThresholdType(str, Enum):
    PERCENTAGE = "PERCENTAGE"
    ABSOLUTE_VALUE = "ABSOLUTE_VALUE"

    __str__ = str.__str__


ActionThresholdTypeOrStr: TypeAlias = Annotated[ActionThresholdType | str, open_enum_validator(ActionThresholdType)]
