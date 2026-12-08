from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCostExplorerServiceBudgetsApi(str, Enum):
    """The current status of the billing view resource."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"

    __str__ = str.__str__


StatusAwsCostExplorerServiceBudgetsApiOrStr: TypeAlias = Annotated[
    StatusAwsCostExplorerServiceBudgetsApi | str, open_enum_validator(StatusAwsCostExplorerServiceBudgetsApi)
]
