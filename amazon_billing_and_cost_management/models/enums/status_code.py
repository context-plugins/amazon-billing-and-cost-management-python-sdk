from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCode(str, Enum):
    """The current health status code of the billing view."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"
    CREATING = "CREATING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


StatusCodeOrStr: TypeAlias = Annotated[StatusCode | str, open_enum_validator(StatusCode)]
