from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .anomaly_date_interval import AnomalyDateInterval, AnomalyDateIntervalDict
from .enums.feedback_get_anomalies_request import FeedbackGetAnomaliesRequestOrStr
from .total_impact_filter import TotalImpactFilter, TotalImpactFilterDict


class GetAnomaliesRequest(SdkBaseModel):
    monitor_arn: Optional[str] = Field(default=UNSET, alias="MonitorArn")
    """Retrieves all of the cost anomalies detected for a specific cost anomaly monitor Amazon Resource Name (ARN)."""

    date_interval: AnomalyDateInterval = Field(alias="DateInterval")
    feedback: Optional[FeedbackGetAnomaliesRequestOrStr] = Field(default=UNSET, alias="Feedback")
    """Filters anomaly results by the feedback field on the anomaly object."""

    total_impact: Optional[TotalImpactFilter] = Field(default=UNSET, alias="TotalImpact")
    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The number of entries a paginated response contains."""


class GetAnomaliesRequestDict(TypedDict):
    monitor_arn: NotRequired[str]
    date_interval: AnomalyDateIntervalDict
    feedback: NotRequired[FeedbackGetAnomaliesRequestOrStr]
    total_impact: NotRequired[TotalImpactFilterDict]
    next_page_token: NotRequired[str]
    max_results: NotRequired[int]
