from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GranularityAwsCostExplorerServiceDashboardApi(str, Enum):
    """The granularity of the retrieved data: HOURLY, DAILY, or MONTHLY."""

    HOURLY = "HOURLY"
    DAILY = "DAILY"
    MONTHLY = "MONTHLY"

    __str__ = str.__str__


GranularityAwsCostExplorerServiceDashboardApiOrStr: TypeAlias = Annotated[
    GranularityAwsCostExplorerServiceDashboardApi | str,
    open_enum_validator(GranularityAwsCostExplorerServiceDashboardApi),
]
