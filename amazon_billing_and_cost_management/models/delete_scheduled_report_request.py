from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteScheduledReportRequest(SdkBaseModel):
    arn: str
    """The ARN of the scheduled report to delete."""


class DeleteScheduledReportRequestDict(TypedDict):
    arn: str
