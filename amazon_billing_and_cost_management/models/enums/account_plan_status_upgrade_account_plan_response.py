from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountPlanStatusUpgradeAccountPlanResponse(str, Enum):
    """This indicates the latest state of the account plan within its lifecycle."""

    NOT_STARTED = "NOT_STARTED"
    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"

    __str__ = str.__str__


AccountPlanStatusUpgradeAccountPlanResponseOrStr: TypeAlias = Annotated[
    AccountPlanStatusUpgradeAccountPlanResponse | str, open_enum_validator(AccountPlanStatusUpgradeAccountPlanResponse)
]
