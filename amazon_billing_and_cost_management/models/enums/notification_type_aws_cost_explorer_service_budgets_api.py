from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NotificationTypeAwsCostExplorerServiceBudgetsApi(str, Enum):
    """Specifies whether the notification is for how much you have spent (ACTUAL) or for how much that you're forecasted
    to spend (FORECASTED)."""

    ACTUAL = "ACTUAL"
    FORECASTED = "FORECASTED"

    __str__ = str.__str__


NotificationTypeAwsCostExplorerServiceBudgetsApiOrStr: TypeAlias = Annotated[
    NotificationTypeAwsCostExplorerServiceBudgetsApi | str,
    open_enum_validator(NotificationTypeAwsCostExplorerServiceBudgetsApi),
]
