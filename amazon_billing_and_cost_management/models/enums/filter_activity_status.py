from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FilterActivityStatus(str, Enum):
    NOT_STARTED = "NOT_STARTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    EXPIRING = "EXPIRING"

    __str__ = str.__str__


FilterActivityStatusOrStr: TypeAlias = Annotated[FilterActivityStatus | str, open_enum_validator(FilterActivityStatus)]
