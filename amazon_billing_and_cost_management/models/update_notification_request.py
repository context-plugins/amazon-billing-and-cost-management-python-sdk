from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .notification import Notification, NotificationDict


class UpdateNotificationRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The accountId that is associated with the budget whose notification you want to update."""

    budget_name: str = Field(alias="BudgetName")
    """The name of the budget whose notification you want to update."""

    old_notification: Notification = Field(alias="OldNotification")
    new_notification: Notification = Field(alias="NewNotification")


class UpdateNotificationRequestDict(TypedDict):
    account_id: str
    budget_name: str
    old_notification: NotificationDict
    new_notification: NotificationDict
