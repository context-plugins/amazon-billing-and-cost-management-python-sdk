from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MemberAccountDiscountVisibilityUpdatePreferencesRequest(str, Enum):
    """Sets the "member account discount visibility" preference."""

    ALL = "All"
    NONE = "None"

    __str__ = str.__str__


MemberAccountDiscountVisibilityUpdatePreferencesRequestOrStr: TypeAlias = Annotated[
    MemberAccountDiscountVisibilityUpdatePreferencesRequest | str,
    open_enum_validator(MemberAccountDiscountVisibilityUpdatePreferencesRequest),
]
