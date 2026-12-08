from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDashboardResponse(SdkBaseModel):
    arn: str
    """The ARN of the dashboard that was deleted."""


class DeleteDashboardResponseDict(TypedDict):
    arn: str
