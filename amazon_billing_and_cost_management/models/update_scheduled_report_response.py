from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateScheduledReportResponse(SdkBaseModel):
    arn: str
    """The ARN of the updated scheduled report."""


class UpdateScheduledReportResponseDict(TypedDict):
    arn: str
