from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingGroupTypeListBillingGroupsFilter(str, Enum):
    STANDARD = "STANDARD"
    TRANSFER_BILLING = "TRANSFER_BILLING"

    __str__ = str.__str__


BillingGroupTypeListBillingGroupsFilterOrStr: TypeAlias = Annotated[
    BillingGroupTypeListBillingGroupsFilter | str, open_enum_validator(BillingGroupTypeListBillingGroupsFilter)
]
