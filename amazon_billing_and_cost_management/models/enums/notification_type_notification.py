from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NotificationTypeNotification(str, Enum):
    """Specifies whether the notification is for how much you have spent (ACTUAL) or for how much that you're forecasted
    to spend (FORECASTED)."""

    ACTUAL = "ACTUAL"
    FORECASTED = "FORECASTED"

    __str__ = str.__str__


NotificationTypeNotificationOrStr: TypeAlias = Annotated[
    NotificationTypeNotification | str, open_enum_validator(NotificationTypeNotification)
]
