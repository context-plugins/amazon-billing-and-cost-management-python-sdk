from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateEnrollmentStatusRequest(str, Enum):
    """Sets the account status."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


StatusUpdateEnrollmentStatusRequestOrStr: TypeAlias = Annotated[
    StatusUpdateEnrollmentStatusRequest | str, open_enum_validator(StatusUpdateEnrollmentStatusRequest)
]
