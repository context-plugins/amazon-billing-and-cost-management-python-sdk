from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .budget import Budget, BudgetDict
from .notification_with_subscribers import NotificationWithSubscribers, NotificationWithSubscribersDict
from .resource_tag import ResourceTag, ResourceTagDict


class CreateBudgetRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The accountId that is associated with the budget."""

    budget: Budget = Field(alias="Budget")
    notifications_with_subscribers: Optional[list[NotificationWithSubscribers]] = Field(
        default=UNSET, alias="NotificationsWithSubscribers"
    )
    """A notification that you want to associate with a budget. A budget can have up to five notifications, and each
    notification can have one SNS subscriber and up to 10 email subscribers. If you include notifications and
    subscribers in your CreateBudget call, Amazon Web Services creates the notifications and subscribers for you."""

    resource_tags: Optional[list[ResourceTag]] = Field(default=UNSET, alias="ResourceTags")
    """An optional list of tags to associate with the specified budget. Each tag consists of a key and a value, and each
    key must be unique for the resource."""


class CreateBudgetRequestDict(TypedDict):
    account_id: str
    budget: BudgetDict
    notifications_with_subscribers: NotRequired[list[NotificationWithSubscribersDict]]
    resource_tags: NotRequired[list[ResourceTagDict]]
