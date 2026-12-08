from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingGroupType(str, Enum):
    """The type of billing group."""

    STANDARD = "STANDARD"
    TRANSFER_BILLING = "TRANSFER_BILLING"

    __str__ = str.__str__


BillingGroupTypeOrStr: TypeAlias = Annotated[BillingGroupType | str, open_enum_validator(BillingGroupType)]
