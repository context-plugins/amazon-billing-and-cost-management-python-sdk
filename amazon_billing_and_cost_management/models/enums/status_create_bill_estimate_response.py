from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreateBillEstimateResponse(str, Enum):
    """The status of your newly created Bill estimate. Bill estimate creation can take anywhere between 8 to 12 hours.
    The status will allow you to identify when the Bill estimate is complete or has failed."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusCreateBillEstimateResponseOrStr: TypeAlias = Annotated[
    StatusCreateBillEstimateResponse | str, open_enum_validator(StatusCreateBillEstimateResponse)
]
