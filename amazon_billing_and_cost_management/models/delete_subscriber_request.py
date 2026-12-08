from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .budgets_subscriber import BudgetsSubscriber, BudgetsSubscriberDict
from .notification import Notification, NotificationDict


class DeleteSubscriberRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The accountId that is associated with the budget whose subscriber you want to delete."""

    budget_name: str = Field(alias="BudgetName")
    """The name of the budget whose subscriber you want to delete."""

    notification: Notification = Field(alias="Notification")
    subscriber: BudgetsSubscriber = Field(alias="Subscriber")


class DeleteSubscriberRequestDict(TypedDict):
    account_id: str
    budget_name: str
    notification: NotificationDict
    subscriber: BudgetsSubscriberDict
