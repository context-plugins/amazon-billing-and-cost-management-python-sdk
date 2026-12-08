from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountScope(str, Enum):
    """The account scope that you want your analysis for."""

    PAYER = "PAYER"
    LINKED = "LINKED"

    __str__ = str.__str__


AccountScopeOrStr: TypeAlias = Annotated[AccountScope | str, open_enum_validator(AccountScope)]
