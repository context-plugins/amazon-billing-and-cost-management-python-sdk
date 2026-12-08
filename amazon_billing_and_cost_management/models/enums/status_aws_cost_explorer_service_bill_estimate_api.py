from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCostExplorerServiceBillEstimateApi(str, Enum):
    """The current status of the bill estimate."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAwsCostExplorerServiceBillEstimateApiOrStr: TypeAlias = Annotated[
    StatusAwsCostExplorerServiceBillEstimateApi | str, open_enum_validator(StatusAwsCostExplorerServiceBillEstimateApi)
]
