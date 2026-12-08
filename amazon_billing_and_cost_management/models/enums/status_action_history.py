from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusActionHistory(str, Enum):
    """The status of action at the time of the event."""

    STANDBY = "STANDBY"
    PENDING = "PENDING"
    EXECUTION_IN_PROGRESS = "EXECUTION_IN_PROGRESS"
    EXECUTION_SUCCESS = "EXECUTION_SUCCESS"
    EXECUTION_FAILURE = "EXECUTION_FAILURE"
    REVERSE_IN_PROGRESS = "REVERSE_IN_PROGRESS"
    REVERSE_SUCCESS = "REVERSE_SUCCESS"
    REVERSE_FAILURE = "REVERSE_FAILURE"
    RESET_IN_PROGRESS = "RESET_IN_PROGRESS"
    RESET_FAILURE = "RESET_FAILURE"

    __str__ = str.__str__


StatusActionHistoryOrStr: TypeAlias = Annotated[StatusActionHistory | str, open_enum_validator(StatusActionHistory)]
