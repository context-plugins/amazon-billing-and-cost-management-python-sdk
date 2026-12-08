from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bcm_dashboards_health_status import BcmDashboardsHealthStatus, BcmDashboardsHealthStatusDict


class ExecuteScheduledReportResponse(SdkBaseModel):
    health_status: Optional[BcmDashboardsHealthStatus] = Field(default=UNSET, alias="healthStatus")
    execution_triggered: Optional[bool] = Field(default=UNSET, alias="executionTriggered")
    """Indicates whether the execution was successfully triggered."""


class ExecuteScheduledReportResponseDict(TypedDict):
    health_status: NotRequired[BcmDashboardsHealthStatusDict]
    execution_triggered: NotRequired[bool]
