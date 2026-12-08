from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MemberAccountDiscountVisibilityUpdatePreferencesResponse(str, Enum):
    """Shows the status of the "member account discount visibility" preference."""

    ALL = "All"
    NONE = "None"

    __str__ = str.__str__


MemberAccountDiscountVisibilityUpdatePreferencesResponseOrStr: TypeAlias = Annotated[
    MemberAccountDiscountVisibilityUpdatePreferencesResponse | str,
    open_enum_validator(MemberAccountDiscountVisibilityUpdatePreferencesResponse),
]
