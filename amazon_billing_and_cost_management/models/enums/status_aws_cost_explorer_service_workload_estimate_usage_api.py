from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCostExplorerServiceWorkloadEstimateUsageApi(str, Enum):
    """The current status of the created usage estimate."""

    VALID = "VALID"
    INVALID = "INVALID"
    STALE = "STALE"

    __str__ = str.__str__


StatusAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr: TypeAlias = Annotated[
    StatusAwsCostExplorerServiceWorkloadEstimateUsageApi | str,
    open_enum_validator(StatusAwsCostExplorerServiceWorkloadEstimateUsageApi),
]
