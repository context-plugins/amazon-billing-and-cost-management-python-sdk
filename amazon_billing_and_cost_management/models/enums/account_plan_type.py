from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountPlanType(str, Enum):
    """The plan type for the account."""

    FREE = "FREE"
    PAID = "PAID"

    __str__ = str.__str__


AccountPlanTypeOrStr: TypeAlias = Annotated[AccountPlanType | str, open_enum_validator(AccountPlanType)]
