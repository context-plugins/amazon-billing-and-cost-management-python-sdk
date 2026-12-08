from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchOptionAbsent(str, Enum):
    EQUALS = "EQUALS"
    ABSENT = "ABSENT"
    STARTS_WITH = "STARTS_WITH"
    ENDS_WITH = "ENDS_WITH"
    CONTAINS = "CONTAINS"
    GREATER_THAN_OR_EQUAL = "GREATER_THAN_OR_EQUAL"
    CASE_SENSITIVE = "CASE_SENSITIVE"
    CASE_INSENSITIVE = "CASE_INSENSITIVE"

    __str__ = str.__str__


MatchOptionAbsentOrStr: TypeAlias = Annotated[MatchOptionAbsent | str, open_enum_validator(MatchOptionAbsent)]
