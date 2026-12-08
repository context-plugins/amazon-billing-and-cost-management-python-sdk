from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchOptionStartswith(str, Enum):
    """The match option for the filter (e.g., equals, contains)."""

    EQUALS = "EQUALS"
    STARTS_WITH = "STARTS_WITH"
    CONTAINS = "CONTAINS"

    __str__ = str.__str__


MatchOptionStartswithOrStr: TypeAlias = Annotated[
    MatchOptionStartswith | str, open_enum_validator(MatchOptionStartswith)
]
