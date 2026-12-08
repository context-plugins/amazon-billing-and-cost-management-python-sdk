from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FeedbackGetAnomaliesRequest(str, Enum):
    """Filters anomaly results by the feedback field on the anomaly object."""

    YES = "YES"
    NO = "NO"
    PLANNED_ACTIVITY = "PLANNED_ACTIVITY"

    __str__ = str.__str__


FeedbackGetAnomaliesRequestOrStr: TypeAlias = Annotated[
    FeedbackGetAnomaliesRequest | str, open_enum_validator(FeedbackGetAnomaliesRequest)
]
