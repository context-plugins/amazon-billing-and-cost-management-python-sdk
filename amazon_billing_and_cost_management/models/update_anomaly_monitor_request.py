from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateAnomalyMonitorRequest(SdkBaseModel):
    monitor_arn: str = Field(alias="MonitorArn")
    """Cost anomaly monitor Amazon Resource Names (ARNs)."""

    monitor_name: Optional[str] = Field(default=UNSET, alias="MonitorName")
    """The new name for the cost anomaly monitor."""


class UpdateAnomalyMonitorRequestDict(TypedDict):
    monitor_arn: str
    monitor_name: NotRequired[str]
