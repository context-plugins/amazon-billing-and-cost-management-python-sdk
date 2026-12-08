from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .budgets_subscriber import BudgetsSubscriber, BudgetsSubscriberDict


class DescribeSubscribersForNotificationResponse(SdkBaseModel):
    subscribers: Optional[list[BudgetsSubscriber]] = Field(default=UNSET, alias="Subscribers")
    """A list of subscribers that are associated with a notification."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token in the service response that indicates the next set of results that you can retrieve."""


class DescribeSubscribersForNotificationResponseDict(TypedDict):
    subscribers: NotRequired[list[BudgetsSubscriberDict]]
    next_token: NotRequired[str]
