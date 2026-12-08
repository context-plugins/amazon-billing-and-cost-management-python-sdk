from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCodeAwsCostExplorerServiceOperationsApi(str, Enum):
    """The code for the status of the execution."""

    INITIATION_IN_PROCESS = "INITIATION_IN_PROCESS"
    QUERY_QUEUED = "QUERY_QUEUED"
    QUERY_IN_PROCESS = "QUERY_IN_PROCESS"
    QUERY_FAILURE = "QUERY_FAILURE"
    DELIVERY_IN_PROCESS = "DELIVERY_IN_PROCESS"
    DELIVERY_SUCCESS = "DELIVERY_SUCCESS"
    DELIVERY_FAILURE = "DELIVERY_FAILURE"

    __str__ = str.__str__


StatusCodeAwsCostExplorerServiceOperationsApiOrStr: TypeAlias = Annotated[
    StatusCodeAwsCostExplorerServiceOperationsApi | str,
    open_enum_validator(StatusCodeAwsCostExplorerServiceOperationsApi),
]
