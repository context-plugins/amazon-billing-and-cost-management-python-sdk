from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantOlutfc(str, Enum):
    """The status of your TRN stored in the system after processing. Based on the validation occurring on the TRN, the
    status can be Verified, Pending or Rejected."""

    VERIFIED = "Verified"
    PENDING = "Pending"
    DELETED = "Deleted"
    REJECTED = "Rejected"

    __str__ = str.__str__


StatusVariantOlutfcOrStr: TypeAlias = Annotated[StatusVariantOlutfc | str, open_enum_validator(StatusVariantOlutfc)]
