from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateDashboardResponse(SdkBaseModel):
    arn: str
    """The ARN of the updated dashboard."""


class UpdateDashboardResponseDict(TypedDict):
    arn: str
