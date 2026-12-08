from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .notification import Notification, NotificationDict


class DeleteNotificationRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The accountId that is associated with the budget whose notification you want to delete."""

    budget_name: str = Field(alias="BudgetName")
    """The name of the budget whose notification you want to delete."""

    notification: Notification = Field(alias="Notification")


class DeleteNotificationRequestDict(TypedDict):
    account_id: str
    budget_name: str
    notification: NotificationDict
