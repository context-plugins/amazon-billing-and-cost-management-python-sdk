from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountPlanStatus(str, Enum):
    """The current status for the account plan."""

    NOT_STARTED = "NOT_STARTED"
    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"

    __str__ = str.__str__


AccountPlanStatusOrStr: TypeAlias = Annotated[AccountPlanStatus | str, open_enum_validator(AccountPlanStatus)]
