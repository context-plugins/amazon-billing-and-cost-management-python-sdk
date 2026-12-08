from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListBillingGroupsFilter(str, Enum):
    ACTIVE = "ACTIVE"
    PRIMARY_ACCOUNT_MISSING = "PRIMARY_ACCOUNT_MISSING"
    PENDING = "PENDING"

    __str__ = str.__str__


StatusListBillingGroupsFilterOrStr: TypeAlias = Annotated[
    StatusListBillingGroupsFilter | str, open_enum_validator(StatusListBillingGroupsFilter)
]
