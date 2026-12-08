from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateAnomalySubscriptionResponse(SdkBaseModel):
    subscription_arn: str = Field(alias="SubscriptionArn")
    """The unique identifier of your newly created cost anomaly subscription."""


class CreateAnomalySubscriptionResponseDict(TypedDict):
    subscription_arn: str
