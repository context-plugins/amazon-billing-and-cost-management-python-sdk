from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bcm_dashboards_resource_tag import BcmDashboardsResourceTag, BcmDashboardsResourceTagDict
from .scheduled_report_input import ScheduledReportInput, ScheduledReportInputDict


class CreateScheduledReportRequest(SdkBaseModel):
    scheduled_report: ScheduledReportInput = Field(alias="scheduledReport")
    resource_tags: Optional[list[BcmDashboardsResourceTag]] = Field(default=UNSET, alias="resourceTags")
    """The tags to apply to the scheduled report resource for organization and management."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class CreateScheduledReportRequestDict(TypedDict):
    scheduled_report: ScheduledReportInputDict
    resource_tags: NotRequired[list[BcmDashboardsResourceTagDict]]
    client_token: NotRequired[str]
