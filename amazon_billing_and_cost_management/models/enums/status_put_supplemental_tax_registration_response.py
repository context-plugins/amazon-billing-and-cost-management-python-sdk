from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPutSupplementalTaxRegistrationResponse(str, Enum):
    """The status of the supplemental TRN stored in the system after processing. Based on the validation occurring on
    the TRN, the status can be Verified, Pending, Rejected, or Deleted."""

    VERIFIED = "Verified"
    PENDING = "Pending"
    DELETED = "Deleted"
    REJECTED = "Rejected"

    __str__ = str.__str__


StatusPutSupplementalTaxRegistrationResponseOrStr: TypeAlias = Annotated[
    StatusPutSupplementalTaxRegistrationResponse | str,
    open_enum_validator(StatusPutSupplementalTaxRegistrationResponse),
]
