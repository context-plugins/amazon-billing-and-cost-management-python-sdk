from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupSharingPreference(str, Enum):
    """The setting for the reserved instance and savings plan group sharing used in this estimate."""

    OPEN = "OPEN"
    PRIORITIZED = "PRIORITIZED"
    RESTRICTED = "RESTRICTED"

    __str__ = str.__str__


GroupSharingPreferenceOrStr: TypeAlias = Annotated[
    GroupSharingPreference | str, open_enum_validator(GroupSharingPreference)
]
