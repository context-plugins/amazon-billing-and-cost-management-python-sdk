from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateBillScenarioResponse(str, Enum):
    """The current status of the updated bill scenario."""

    READY = "READY"
    LOCKED = "LOCKED"
    FAILED = "FAILED"
    STALE = "STALE"

    __str__ = str.__str__


StatusUpdateBillScenarioResponseOrStr: TypeAlias = Annotated[
    StatusUpdateBillScenarioResponse | str, open_enum_validator(StatusUpdateBillScenarioResponse)
]
