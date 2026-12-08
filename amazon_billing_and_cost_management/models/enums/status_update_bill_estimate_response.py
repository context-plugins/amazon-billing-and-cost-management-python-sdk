from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateBillEstimateResponse(str, Enum):
    """The current status of the updated bill estimate."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusUpdateBillEstimateResponseOrStr: TypeAlias = Annotated[
    StatusUpdateBillEstimateResponse | str, open_enum_validator(StatusUpdateBillEstimateResponse)
]
