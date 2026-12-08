from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .budgets_subscriber import BudgetsSubscriber, BudgetsSubscriberDict
from .notification import Notification, NotificationDict


class NotificationWithSubscribers(SdkBaseModel):
    notification: Notification = Field(alias="Notification")
    subscribers: list[BudgetsSubscriber] = Field(alias="Subscribers")
    """A list of subscribers who are subscribed to this notification."""


class NotificationWithSubscribersDict(TypedDict):
    notification: NotificationDict
    subscribers: list[BudgetsSubscriberDict]
