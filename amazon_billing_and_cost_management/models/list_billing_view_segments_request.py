from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_view_segment_time_range import BillingViewSegmentTimeRange, BillingViewSegmentTimeRangeDict


class ListBillingViewSegmentsRequest(SdkBaseModel):
    time_range: Optional[BillingViewSegmentTimeRange] = Field(default=UNSET, alias="timeRange")
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) that uniquely identifies the billing view to query. If you don't provide an ARN,
    the caller's PRIMARY billing view is used. The ARN must reference a primary billing view. Custom billing views
    aren't supported."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The number of entries a paginated response contains. Valid values range from 1 to 100. The default is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that is used on subsequent calls to list billing view segments."""


class ListBillingViewSegmentsRequestDict(TypedDict):
    time_range: NotRequired[BillingViewSegmentTimeRangeDict]
    arn: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
