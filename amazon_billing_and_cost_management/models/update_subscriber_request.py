from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .budgets_subscriber import BudgetsSubscriber, BudgetsSubscriberDict
from .notification import Notification, NotificationDict


class UpdateSubscriberRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The accountId that is associated with the budget whose subscriber you want to update."""

    budget_name: str = Field(alias="BudgetName")
    """The name of the budget whose subscriber you want to update."""

    notification: Notification = Field(alias="Notification")
    old_subscriber: BudgetsSubscriber = Field(alias="OldSubscriber")
    new_subscriber: BudgetsSubscriber = Field(alias="NewSubscriber")


class UpdateSubscriberRequestDict(TypedDict):
    account_id: str
    budget_name: str
    notification: NotificationDict
    old_subscriber: BudgetsSubscriberDict
    new_subscriber: BudgetsSubscriberDict
