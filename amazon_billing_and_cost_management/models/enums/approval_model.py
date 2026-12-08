from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApprovalModel(str, Enum):
    """This specifies if the action needs manual or automatic approval."""

    AUTOMATIC = "AUTOMATIC"
    MANUAL = "MANUAL"

    __str__ = str.__str__


ApprovalModelOrStr: TypeAlias = Annotated[ApprovalModel | str, open_enum_validator(ApprovalModel)]
