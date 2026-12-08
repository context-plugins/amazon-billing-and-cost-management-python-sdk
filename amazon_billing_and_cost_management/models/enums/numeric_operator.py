from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NumericOperator(str, Enum):
    """The comparing value that's used in the filter."""

    EQUAL = "EQUAL"
    GREATER_THAN_OR_EQUAL = "GREATER_THAN_OR_EQUAL"
    LESS_THAN_OR_EQUAL = "LESS_THAN_OR_EQUAL"
    GREATER_THAN = "GREATER_THAN"
    LESS_THAN = "LESS_THAN"
    BETWEEN = "BETWEEN"

    __str__ = str.__str__


NumericOperatorOrStr: TypeAlias = Annotated[NumericOperator | str, open_enum_validator(NumericOperator)]
