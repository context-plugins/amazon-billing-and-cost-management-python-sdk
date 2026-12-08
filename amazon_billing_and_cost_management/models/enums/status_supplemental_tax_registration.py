from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSupplementalTaxRegistration(str, Enum):
    """The status of your TRN."""

    VERIFIED = "Verified"
    PENDING = "Pending"
    DELETED = "Deleted"
    REJECTED = "Rejected"

    __str__ = str.__str__


StatusSupplementalTaxRegistrationOrStr: TypeAlias = Annotated[
    StatusSupplementalTaxRegistration | str, open_enum_validator(StatusSupplementalTaxRegistration)
]
