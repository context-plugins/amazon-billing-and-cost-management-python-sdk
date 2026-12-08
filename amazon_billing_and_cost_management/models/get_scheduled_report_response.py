from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .scheduled_report import ScheduledReport, ScheduledReportDict


class GetScheduledReportResponse(SdkBaseModel):
    scheduled_report: ScheduledReport = Field(alias="scheduledReport")


class GetScheduledReportResponseDict(TypedDict):
    scheduled_report: ScheduledReportDict
