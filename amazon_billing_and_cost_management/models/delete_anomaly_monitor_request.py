from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAnomalyMonitorRequest(SdkBaseModel):
    monitor_arn: str = Field(alias="MonitorArn")
    """The unique identifier of the cost anomaly monitor that you want to delete."""


class DeleteAnomalyMonitorRequestDict(TypedDict):
    monitor_arn: str
