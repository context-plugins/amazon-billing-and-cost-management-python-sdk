from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.frequency import FrequencyOrStr
from .expression import Expression, ExpressionDict
from .subscriber import Subscriber, SubscriberDict


class AnomalySubscription(SdkBaseModel):
    subscription_arn: Optional[str] = Field(default=UNSET, alias="SubscriptionArn")
    """The AnomalySubscription Amazon Resource Name (ARN)."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """Your unique account identifier."""

    monitor_arn_list: list[str] = Field(alias="MonitorArnList")
    """A list of cost anomaly monitors."""

    subscribers: list[Subscriber] = Field(alias="Subscribers")
    """A list of subscribers to notify."""

    threshold: Optional[float] = Field(default=UNSET, alias="Threshold")
    """(deprecated) An absolute dollar value that must be exceeded by the anomaly's total impact (see Impact for more
    details) for an anomaly notification to be generated. This field has been deprecated. To specify a threshold, use
    ThresholdExpression. Continued use of Threshold will be treated as shorthand syntax for a ThresholdExpression. One
    of Threshold or ThresholdExpression is required for this resource. You cannot specify both."""

    frequency: FrequencyOrStr = Field(alias="Frequency")
    """The frequency that anomaly notifications are sent. Notifications are sent either over email (for DAILY and WEEKLY
    frequencies) or SNS (for IMMEDIATE frequency). For more information, see Creating an Amazon SNS topic for anomaly
    notifications."""

    subscription_name: str = Field(alias="SubscriptionName")
    """The name for the subscription."""

    threshold_expression: Optional[Expression] = Field(default=UNSET, alias="ThresholdExpression")


class AnomalySubscriptionDict(TypedDict):
    subscription_arn: NotRequired[str]
    account_id: NotRequired[str]
    monitor_arn_list: list[str]
    subscribers: list[SubscriberDict]
    threshold: NotRequired[float]
    frequency: FrequencyOrStr
    subscription_name: str
    threshold_expression: NotRequired[ExpressionDict]
