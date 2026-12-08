from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCostExplorerServiceOperationsApi(str, Enum):
    """The status of your TRN. This can be either Verified, Pending, Deleted, or Rejected. If the status is Rejected,
    see statusReason for the reason."""

    VERIFIED = "Verified"
    PENDING = "Pending"
    DELETED = "Deleted"
    REJECTED = "Rejected"

    __str__ = str.__str__


StatusAwsCostExplorerServiceOperationsApiOrStr: TypeAlias = Annotated[
    StatusAwsCostExplorerServiceOperationsApi | str, open_enum_validator(StatusAwsCostExplorerServiceOperationsApi)
]
