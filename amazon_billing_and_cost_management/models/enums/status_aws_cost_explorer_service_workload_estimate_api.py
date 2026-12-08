from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCostExplorerServiceWorkloadEstimateApi(str, Enum):
    """The current status of the workload estimate."""

    UPDATING = "UPDATING"
    VALID = "VALID"
    INVALID = "INVALID"
    ACTION_NEEDED = "ACTION_NEEDED"

    __str__ = str.__str__


StatusAwsCostExplorerServiceWorkloadEstimateApiOrStr: TypeAlias = Annotated[
    StatusAwsCostExplorerServiceWorkloadEstimateApi | str,
    open_enum_validator(StatusAwsCostExplorerServiceWorkloadEstimateApi),
]
