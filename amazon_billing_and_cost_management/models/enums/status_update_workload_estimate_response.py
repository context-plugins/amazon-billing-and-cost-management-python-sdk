from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateWorkloadEstimateResponse(str, Enum):
    """The current status of the updated workload estimate."""

    UPDATING = "UPDATING"
    VALID = "VALID"
    INVALID = "INVALID"
    ACTION_NEEDED = "ACTION_NEEDED"

    __str__ = str.__str__


StatusUpdateWorkloadEstimateResponseOrStr: TypeAlias = Annotated[
    StatusUpdateWorkloadEstimateResponse | str, open_enum_validator(StatusUpdateWorkloadEstimateResponse)
]
