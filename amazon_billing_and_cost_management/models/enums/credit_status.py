from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CreditStatus(str, Enum):
    """Whether the credit participates in billing runs. Valid values: ENABLED, DISABLED."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


CreditStatusOrStr: TypeAlias = Annotated[CreditStatus | str, open_enum_validator(CreditStatus)]
