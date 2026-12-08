from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .budgets_subscriber import BudgetsSubscriber, BudgetsSubscriberDict
from .notification import Notification, NotificationDict


class CreateNotificationRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The accountId that is associated with the budget that you want to create a notification for."""

    budget_name: str = Field(alias="BudgetName")
    """The name of the budget that you want Amazon Web Services to notify you about. Budget names must be unique within
    an account."""

    notification: Notification = Field(alias="Notification")
    subscribers: list[BudgetsSubscriber] = Field(alias="Subscribers")
    """A list of subscribers that you want to associate with the notification. Each notification can have one SNS
    subscriber and up to 10 email subscribers."""


class CreateNotificationRequestDict(TypedDict):
    account_id: str
    budget_name: str
    notification: NotificationDict
    subscribers: list[BudgetsSubscriberDict]
