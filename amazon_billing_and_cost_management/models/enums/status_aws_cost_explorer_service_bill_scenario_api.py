from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCostExplorerServiceBillScenarioApi(str, Enum):
    """The current status of the bill scenario."""

    READY = "READY"
    LOCKED = "LOCKED"
    FAILED = "FAILED"
    STALE = "STALE"

    __str__ = str.__str__


StatusAwsCostExplorerServiceBillScenarioApiOrStr: TypeAlias = Annotated[
    StatusAwsCostExplorerServiceBillScenarioApi | str, open_enum_validator(StatusAwsCostExplorerServiceBillScenarioApi)
]
