from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_report_summary import ScheduledReportSummary, ScheduledReportSummaryDict


class ListScheduledReportsResponse(SdkBaseModel):
    scheduled_reports: list[ScheduledReportSummary] = Field(alias="scheduledReports")
    """An array of scheduled report summaries, containing basic information about each scheduled report."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. Not returned if there are no more results to retrieve."""


class ListScheduledReportsResponseDict(TypedDict):
    scheduled_reports: list[ScheduledReportSummaryDict]
    next_token: NotRequired[str]
