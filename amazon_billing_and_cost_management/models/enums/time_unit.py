from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimeUnit(str, Enum):
    """The length of time until a budget resets the actual and forecasted spend."""

    DAILY = "DAILY"
    MONTHLY = "MONTHLY"
    QUARTERLY = "QUARTERLY"
    ANNUALLY = "ANNUALLY"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


TimeUnitOrStr: TypeAlias = Annotated[TimeUnit | str, open_enum_validator(TimeUnit)]
