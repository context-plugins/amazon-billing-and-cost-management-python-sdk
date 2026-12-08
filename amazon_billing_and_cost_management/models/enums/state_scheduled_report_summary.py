from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateScheduledReportSummary(str, Enum):
    """The state of the schedule: ENABLED or DISABLED."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StateScheduledReportSummaryOrStr: TypeAlias = Annotated[
    StateScheduledReportSummary | str, open_enum_validator(StateScheduledReportSummary)
]
