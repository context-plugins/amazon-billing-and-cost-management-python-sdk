from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NotificationState(str, Enum):
    """Specifies whether this notification is in alarm. If a budget notification is in the ALARM state, you passed the
    set threshold for the budget."""

    OK = "OK"
    ALARM = "ALARM"

    __str__ = str.__str__


NotificationStateOrStr: TypeAlias = Annotated[NotificationState | str, open_enum_validator(NotificationState)]
