from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .budget_notifications_for_account import BudgetNotificationsForAccount, BudgetNotificationsForAccountDict


class DescribeBudgetNotificationsForAccountResponse(SdkBaseModel):
    budget_notifications_for_account: Optional[list[BudgetNotificationsForAccount]] = Field(
        default=UNSET, alias="BudgetNotificationsForAccount"
    )
    """A list of budget names and associated notifications for an account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")


class DescribeBudgetNotificationsForAccountResponseDict(TypedDict):
    budget_notifications_for_account: NotRequired[list[BudgetNotificationsForAccountDict]]
    next_token: NotRequired[str]
