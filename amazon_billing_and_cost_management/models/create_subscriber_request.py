from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .budgets_subscriber import BudgetsSubscriber, BudgetsSubscriberDict
from .notification import Notification, NotificationDict


class CreateSubscriberRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The accountId that is associated with the budget that you want to create a subscriber for."""

    budget_name: str = Field(alias="BudgetName")
    """The name of the budget that you want to subscribe to. Budget names must be unique within an account."""

    notification: Notification = Field(alias="Notification")
    subscriber: BudgetsSubscriber = Field(alias="Subscriber")


class CreateSubscriberRequestDict(TypedDict):
    account_id: str
    budget_name: str
    notification: NotificationDict
    subscriber: BudgetsSubscriberDict
