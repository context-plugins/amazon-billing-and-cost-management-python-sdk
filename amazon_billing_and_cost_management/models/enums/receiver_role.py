from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReceiverRole(str, Enum):
    """The role of the invoice receiver to filter by. When ReceiverRole is specified: Data is available starting
    2025-06-01. Queries for periods before 2025-06-01 return a validation error. TimeInterval supports a time interval
    of up to 5 years. Without ReceiverRole, TimeInterval is limited to one month."""

    SELLER = "SELLER"
    RESELLER = "RESELLER"
    BUYER = "BUYER"

    __str__ = str.__str__


ReceiverRoleOrStr: TypeAlias = Annotated[ReceiverRole | str, open_enum_validator(ReceiverRole)]
