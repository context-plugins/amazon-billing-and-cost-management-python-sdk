from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusBillingGroupListElement(str, Enum):
    """The billing group status. Only one of the valid values can be used."""

    ACTIVE = "ACTIVE"
    PRIMARY_ACCOUNT_MISSING = "PRIMARY_ACCOUNT_MISSING"
    PENDING = "PENDING"

    __str__ = str.__str__


StatusBillingGroupListElementOrStr: TypeAlias = Annotated[
    StatusBillingGroupListElement | str, open_enum_validator(StatusBillingGroupListElement)
]
