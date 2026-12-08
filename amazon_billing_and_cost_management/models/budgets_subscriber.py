from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.subscription_type import SubscriptionTypeOrStr


class BudgetsSubscriber(SdkBaseModel):
    subscription_type: SubscriptionTypeOrStr = Field(alias="SubscriptionType")
    """The type of notification that Amazon Web Services sends to a subscriber."""

    address: str = Field(alias="Address")
    """The address that Amazon Web Services sends budget notifications to, either an SNS topic or an email. When you
    create a subscriber, the value of Address can't contain line breaks."""


class BudgetsSubscriberDict(TypedDict):
    subscription_type: SubscriptionTypeOrStr
    address: str
