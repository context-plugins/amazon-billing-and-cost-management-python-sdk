from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.frequency_update_anomaly_subscription_request import FrequencyUpdateAnomalySubscriptionRequestOrStr
from .expression import Expression, ExpressionDict
from .subscriber import Subscriber, SubscriberDict


class UpdateAnomalySubscriptionRequest(SdkBaseModel):
    subscription_arn: str = Field(alias="SubscriptionArn")
    """A cost anomaly subscription Amazon Resource Name (ARN)."""

    threshold: Optional[float] = Field(default=UNSET, alias="Threshold")
    """(deprecated) The update to the threshold value for receiving notifications. This field has been deprecated. To
    update a threshold, use ThresholdExpression. Continued use of Threshold will be treated as shorthand syntax for a
    ThresholdExpression. You can specify either Threshold or ThresholdExpression, but not both."""

    frequency: Optional[FrequencyUpdateAnomalySubscriptionRequestOrStr] = Field(default=UNSET, alias="Frequency")
    """The update to the frequency value that subscribers receive notifications."""

    monitor_arn_list: Optional[list[str]] = Field(default=UNSET, alias="MonitorArnList")
    """A list of cost anomaly monitor ARNs."""

    subscribers: Optional[list[Subscriber]] = Field(default=UNSET, alias="Subscribers")
    """The update to the subscriber list."""

    subscription_name: Optional[str] = Field(default=UNSET, alias="SubscriptionName")
    """The new name of the subscription."""

    threshold_expression: Optional[Expression] = Field(default=UNSET, alias="ThresholdExpression")


class UpdateAnomalySubscriptionRequestDict(TypedDict):
    subscription_arn: str
    threshold: NotRequired[float]
    frequency: NotRequired[FrequencyUpdateAnomalySubscriptionRequestOrStr]
    monitor_arn_list: NotRequired[list[str]]
    subscribers: NotRequired[list[SubscriberDict]]
    subscription_name: NotRequired[str]
    threshold_expression: NotRequired[ExpressionDict]
