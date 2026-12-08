from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCodeAwsCostExplorerServiceExportApi(str, Enum):
    """The status code for the request."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"

    __str__ = str.__str__


StatusCodeAwsCostExplorerServiceExportApiOrStr: TypeAlias = Annotated[
    StatusCodeAwsCostExplorerServiceExportApi | str, open_enum_validator(StatusCodeAwsCostExplorerServiceExportApi)
]
