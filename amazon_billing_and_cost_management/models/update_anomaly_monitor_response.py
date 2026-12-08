from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateAnomalyMonitorResponse(SdkBaseModel):
    monitor_arn: str = Field(alias="MonitorArn")
    """A cost anomaly monitor ARN."""


class UpdateAnomalyMonitorResponseDict(TypedDict):
    monitor_arn: str
