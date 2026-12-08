from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAccountEnrollmentStatus(str, Enum):
    """The account enrollment status."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


StatusAccountEnrollmentStatusOrStr: TypeAlias = Annotated[
    StatusAccountEnrollmentStatus | str, open_enum_validator(StatusAccountEnrollmentStatus)
]
