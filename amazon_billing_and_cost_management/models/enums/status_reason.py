from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReason(str, Enum):
    SOURCE_VIEW_UNHEALTHY = "SOURCE_VIEW_UNHEALTHY"
    SOURCE_VIEW_UPDATING = "SOURCE_VIEW_UPDATING"
    SOURCE_VIEW_ACCESS_DENIED = "SOURCE_VIEW_ACCESS_DENIED"
    SOURCE_VIEW_NOT_FOUND = "SOURCE_VIEW_NOT_FOUND"
    CYCLIC_DEPENDENCY = "CYCLIC_DEPENDENCY"
    SOURCE_VIEW_DEPTH_EXCEEDED = "SOURCE_VIEW_DEPTH_EXCEEDED"
    AGGREGATE_SOURCE = "AGGREGATE_SOURCE"
    VIEW_OWNER_NOT_MANAGEMENT_ACCOUNT = "VIEW_OWNER_NOT_MANAGEMENT_ACCOUNT"

    __str__ = str.__str__


StatusReasonOrStr: TypeAlias = Annotated[StatusReason | str, open_enum_validator(StatusReason)]
