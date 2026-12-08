from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Method(str, Enum):
    """The method that's used to define how to split your source costs across your targets. Proportional - Allocates
    charges across your targets based on the proportional weighted cost of each target. Fixed - Allocates charges across
    your targets based on your defined allocation percentage. >Even - Allocates costs evenly across all targets."""

    FIXED = "FIXED"
    PROPORTIONAL = "PROPORTIONAL"
    EVEN = "EVEN"

    __str__ = str.__str__


MethodOrStr: TypeAlias = Annotated[Method | str, open_enum_validator(Method)]
