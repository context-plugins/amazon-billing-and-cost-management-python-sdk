from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimeUnitAwsCostExplorerServiceOperationsApi(str, Enum):
    DAILY = "DAILY"
    MONTHLY = "MONTHLY"
    QUARTERLY = "QUARTERLY"
    ANNUALLY = "ANNUALLY"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


TimeUnitAwsCostExplorerServiceOperationsApiOrStr: TypeAlias = Annotated[
    TimeUnitAwsCostExplorerServiceOperationsApi | str, open_enum_validator(TimeUnitAwsCostExplorerServiceOperationsApi)
]
