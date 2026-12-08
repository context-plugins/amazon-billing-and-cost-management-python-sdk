from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAwsCostExplorerServiceScheduledReportApi(str, Enum):
    """The state of the schedule. ENABLED means the scheduled report runs according to its schedule expression. DISABLED
    means the scheduled report is paused and will not run until re-enabled."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StateAwsCostExplorerServiceScheduledReportApiOrStr: TypeAlias = Annotated[
    StateAwsCostExplorerServiceScheduledReportApi | str,
    open_enum_validator(StateAwsCostExplorerServiceScheduledReportApi),
]
