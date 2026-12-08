from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetAccountActivityResponse(str, Enum):
    """The current activity status."""

    NOT_STARTED = "NOT_STARTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    EXPIRING = "EXPIRING"

    __str__ = str.__str__


StatusGetAccountActivityResponseOrStr: TypeAlias = Annotated[
    StatusGetAccountActivityResponse | str, open_enum_validator(StatusGetAccountActivityResponse)
]
