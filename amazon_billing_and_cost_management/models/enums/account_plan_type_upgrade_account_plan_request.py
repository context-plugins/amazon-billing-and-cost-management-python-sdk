from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountPlanTypeUpgradeAccountPlanRequest(str, Enum):
    """The target account plan type. This makes it explicit about the change and latest value of the accountPlanType."""

    FREE = "FREE"
    PAID = "PAID"

    __str__ = str.__str__


AccountPlanTypeUpgradeAccountPlanRequestOrStr: TypeAlias = Annotated[
    AccountPlanTypeUpgradeAccountPlanRequest | str, open_enum_validator(AccountPlanTypeUpgradeAccountPlanRequest)
]
