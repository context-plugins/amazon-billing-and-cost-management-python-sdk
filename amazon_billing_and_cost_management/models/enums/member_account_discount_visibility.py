from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MemberAccountDiscountVisibility(str, Enum):
    """Retrieves the status of the "member account discount visibility" preference."""

    ALL = "All"
    NONE = "None"

    __str__ = str.__str__


MemberAccountDiscountVisibilityOrStr: TypeAlias = Annotated[
    MemberAccountDiscountVisibility | str, open_enum_validator(MemberAccountDiscountVisibility)
]
