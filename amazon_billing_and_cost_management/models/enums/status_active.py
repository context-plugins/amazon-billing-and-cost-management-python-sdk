from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusActive(str, Enum):
    """The status of the billing group. Only one of the valid values can be used."""

    ACTIVE = "ACTIVE"
    PRIMARY_ACCOUNT_MISSING = "PRIMARY_ACCOUNT_MISSING"
    PENDING = "PENDING"

    __str__ = str.__str__


StatusActiveOrStr: TypeAlias = Annotated[StatusActive | str, open_enum_validator(StatusActive)]
