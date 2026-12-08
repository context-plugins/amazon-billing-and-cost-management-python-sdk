from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusActivitySummary(str, Enum):
    """The current status of the activity."""

    NOT_STARTED = "NOT_STARTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    EXPIRING = "EXPIRING"

    __str__ = str.__str__


StatusActivitySummaryOrStr: TypeAlias = Annotated[
    StatusActivitySummary | str, open_enum_validator(StatusActivitySummary)
]
