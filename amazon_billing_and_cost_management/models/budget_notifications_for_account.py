from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification_aws_cost_explorer_service_operations_api import (
    NotificationAwsCostExplorerServiceOperationsApi,
    NotificationAwsCostExplorerServiceOperationsApiDict,
)


class BudgetNotificationsForAccount(SdkBaseModel):
    notifications: Optional[list[NotificationAwsCostExplorerServiceOperationsApi]] = Field(
        default=UNSET, alias="Notifications"
    )
    budget_name: Optional[str] = Field(default=UNSET, alias="BudgetName")


class BudgetNotificationsForAccountDict(TypedDict):
    notifications: NotRequired[list[NotificationAwsCostExplorerServiceOperationsApiDict]]
    budget_name: NotRequired[str]
