from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchOptionAwsCostExplorerServiceOperationsApi(str, Enum):
    """Specifies how to apply the filter. Use EQUALS to include matching results or NOT_EQUALS to exclude matching
    results."""

    EQUALS = "EQUALS"
    NOT_EQUALS = "NOT_EQUALS"

    __str__ = str.__str__


MatchOptionAwsCostExplorerServiceOperationsApiOrStr: TypeAlias = Annotated[
    MatchOptionAwsCostExplorerServiceOperationsApi | str,
    open_enum_validator(MatchOptionAwsCostExplorerServiceOperationsApi),
]
