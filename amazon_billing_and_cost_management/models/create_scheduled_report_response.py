from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateScheduledReportResponse(SdkBaseModel):
    arn: str
    """The ARN of the newly created scheduled report."""


class CreateScheduledReportResponseDict(TypedDict):
    arn: str
