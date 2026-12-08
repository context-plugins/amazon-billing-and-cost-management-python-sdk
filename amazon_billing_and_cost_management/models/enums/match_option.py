from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchOption(str, Enum):
    EQUALS = "EQUALS"
    ABSENT = "ABSENT"
    STARTS_WITH = "STARTS_WITH"
    ENDS_WITH = "ENDS_WITH"
    CONTAINS = "CONTAINS"
    CASE_SENSITIVE = "CASE_SENSITIVE"
    CASE_INSENSITIVE = "CASE_INSENSITIVE"
    GREATER_THAN_OR_EQUAL = "GREATER_THAN_OR_EQUAL"

    __str__ = str.__str__


MatchOptionOrStr: TypeAlias = Annotated[MatchOption | str, open_enum_validator(MatchOption)]
