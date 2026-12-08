from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAnomalySubscriptionsRequest(SdkBaseModel):
    subscription_arn_list: Optional[list[str]] = Field(default=UNSET, alias="SubscriptionArnList")
    """A list of cost anomaly subscription ARNs."""

    monitor_arn: Optional[str] = Field(default=UNSET, alias="MonitorArn")
    """Cost anomaly monitor ARNs."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The number of entries a paginated response contains."""


class GetAnomalySubscriptionsRequestDict(TypedDict):
    subscription_arn_list: NotRequired[list[str]]
    monitor_arn: NotRequired[str]
    next_page_token: NotRequired[str]
    max_results: NotRequired[int]
