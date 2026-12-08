from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetScheduledReportRequest(SdkBaseModel):
    arn: str
    """The ARN of the scheduled report to retrieve."""


class GetScheduledReportRequestDict(TypedDict):
    arn: str
