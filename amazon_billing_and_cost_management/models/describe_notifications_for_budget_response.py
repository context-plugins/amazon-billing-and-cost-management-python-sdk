from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification import Notification, NotificationDict


class DescribeNotificationsForBudgetResponse(SdkBaseModel):
    notifications: Optional[list[Notification]] = Field(default=UNSET, alias="Notifications")
    """A list of notifications that are associated with a budget."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token in the service response that indicates the next set of results that you can retrieve."""


class DescribeNotificationsForBudgetResponseDict(TypedDict):
    notifications: NotRequired[list[NotificationDict]]
    next_token: NotRequired[str]
