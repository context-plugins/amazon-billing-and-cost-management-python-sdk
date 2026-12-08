from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountPlanTypeUpgradeAccountPlanResponse(str, Enum):
    """The type of plan for the account."""

    FREE = "FREE"
    PAID = "PAID"

    __str__ = str.__str__


AccountPlanTypeUpgradeAccountPlanResponseOrStr: TypeAlias = Annotated[
    AccountPlanTypeUpgradeAccountPlanResponse | str, open_enum_validator(AccountPlanTypeUpgradeAccountPlanResponse)
]
