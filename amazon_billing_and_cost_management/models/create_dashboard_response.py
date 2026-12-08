from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateDashboardResponse(SdkBaseModel):
    arn: str
    """The ARN of the newly created dashboard."""


class CreateDashboardResponseDict(TypedDict):
    arn: str
