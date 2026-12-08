from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteScheduledReportResponse(SdkBaseModel):
    arn: str
    """The ARN of the scheduled report that was deleted."""


class DeleteScheduledReportResponseDict(TypedDict):
    arn: str
