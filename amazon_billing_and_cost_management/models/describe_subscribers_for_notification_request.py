from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification import Notification, NotificationDict


class DescribeSubscribersForNotificationRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The accountId that is associated with the budget whose subscribers you want descriptions of."""

    budget_name: str = Field(alias="BudgetName")
    """The name of the budget whose subscribers you want descriptions of."""

    notification: Notification = Field(alias="Notification")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional integer that represents how many entries a paginated response contains."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that you include in your request to indicate the next set of results that you want to
    retrieve."""


class DescribeSubscribersForNotificationRequestDict(TypedDict):
    account_id: str
    budget_name: str
    notification: NotificationDict
    max_results: NotRequired[int]
    next_token: NotRequired[str]
