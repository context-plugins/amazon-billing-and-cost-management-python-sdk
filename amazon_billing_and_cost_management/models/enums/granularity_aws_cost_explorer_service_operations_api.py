from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GranularityAwsCostExplorerServiceOperationsApi(str, Enum):
    """How granular you want the data to be. You can enable data at hourly or daily granularity."""

    DAILY = "DAILY"
    MONTHLY = "MONTHLY"
    HOURLY = "HOURLY"

    __str__ = str.__str__


GranularityAwsCostExplorerServiceOperationsApiOrStr: TypeAlias = Annotated[
    GranularityAwsCostExplorerServiceOperationsApi | str,
    open_enum_validator(GranularityAwsCostExplorerServiceOperationsApi),
]
