from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusWorkloadEstimateUsageItem(str, Enum):
    """The current status of this usage item."""

    VALID = "VALID"
    INVALID = "INVALID"
    STALE = "STALE"

    __str__ = str.__str__


StatusWorkloadEstimateUsageItemOrStr: TypeAlias = Annotated[
    StatusWorkloadEstimateUsageItem | str, open_enum_validator(StatusWorkloadEstimateUsageItem)
]
