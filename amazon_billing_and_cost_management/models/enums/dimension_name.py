from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DimensionName(str, Enum):
    """The name of the dimension that's used to group costs. If you specify LINKED_ACCOUNT_NAME, the cost category value
    is based on account name. If you specify TAG, the cost category value is based on the value of the specified tag
    key."""

    LINKED_ACCOUNT_NAME = "LINKED_ACCOUNT_NAME"
    TAG = "TAG"

    __str__ = str.__str__


DimensionNameOrStr: TypeAlias = Annotated[DimensionName | str, open_enum_validator(DimensionName)]
