from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .anomaly_monitor import AnomalyMonitor, AnomalyMonitorDict


class GetAnomalyMonitorsResponse(SdkBaseModel):
    anomaly_monitors: list[AnomalyMonitor] = Field(alias="AnomalyMonitors")
    """A list of cost anomaly monitors that includes the detailed metadata for each monitor."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""


class GetAnomalyMonitorsResponseDict(TypedDict):
    anomaly_monitors: list[AnomalyMonitorDict]
    next_page_token: NotRequired[str]
