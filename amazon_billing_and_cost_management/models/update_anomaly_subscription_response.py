from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateAnomalySubscriptionResponse(SdkBaseModel):
    subscription_arn: str = Field(alias="SubscriptionArn")
    """A cost anomaly subscription ARN."""


class UpdateAnomalySubscriptionResponseDict(TypedDict):
    subscription_arn: str
