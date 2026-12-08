from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAnomalySubscriptionRequest(SdkBaseModel):
    subscription_arn: str = Field(alias="SubscriptionArn")
    """The unique identifier of the cost anomaly subscription that you want to delete."""


class DeleteAnomalySubscriptionRequestDict(TypedDict):
    subscription_arn: str
