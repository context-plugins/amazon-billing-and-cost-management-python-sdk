from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FeedbackAwsCostExplorerServiceOperationsApi(str, Enum):
    """Describes whether the cost anomaly was a planned activity or you considered it an anomaly."""

    YES = "YES"
    NO = "NO"
    PLANNED_ACTIVITY = "PLANNED_ACTIVITY"

    __str__ = str.__str__


FeedbackAwsCostExplorerServiceOperationsApiOrStr: TypeAlias = Annotated[
    FeedbackAwsCostExplorerServiceOperationsApi | str, open_enum_validator(FeedbackAwsCostExplorerServiceOperationsApi)
]
