from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """Indicates if the subscriber accepts the notifications."""

    CONFIRMED = "CONFIRMED"
    DECLINED = "DECLINED"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
