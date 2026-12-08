from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NotificationType(str, Enum):
    ACTUAL = "ACTUAL"
    FORECASTED = "FORECASTED"

    __str__ = str.__str__


NotificationTypeOrStr: TypeAlias = Annotated[NotificationType | str, open_enum_validator(NotificationType)]
