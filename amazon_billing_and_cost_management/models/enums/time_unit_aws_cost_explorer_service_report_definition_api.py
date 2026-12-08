from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimeUnitAwsCostExplorerServiceReportDefinitionApi(str, Enum):
    HOURLY = "HOURLY"
    DAILY = "DAILY"
    MONTHLY = "MONTHLY"

    __str__ = str.__str__


TimeUnitAwsCostExplorerServiceReportDefinitionApiOrStr: TypeAlias = Annotated[
    TimeUnitAwsCostExplorerServiceReportDefinitionApi | str,
    open_enum_validator(TimeUnitAwsCostExplorerServiceReportDefinitionApi),
]
