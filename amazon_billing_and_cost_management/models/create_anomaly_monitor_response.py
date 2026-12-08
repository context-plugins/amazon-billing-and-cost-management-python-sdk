from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateAnomalyMonitorResponse(SdkBaseModel):
    monitor_arn: str = Field(alias="MonitorArn")
    """The unique identifier of your newly created cost anomaly detection monitor."""


class CreateAnomalyMonitorResponseDict(TypedDict):
    monitor_arn: str
