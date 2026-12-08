from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .anomaly_subscription import AnomalySubscription, AnomalySubscriptionDict


class GetAnomalySubscriptionsResponse(SdkBaseModel):
    anomaly_subscriptions: list[AnomalySubscription] = Field(alias="AnomalySubscriptions")
    """A list of cost anomaly subscriptions that includes the detailed metadata for each one."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""


class GetAnomalySubscriptionsResponseDict(TypedDict):
    anomaly_subscriptions: list[AnomalySubscriptionDict]
    next_page_token: NotRequired[str]
