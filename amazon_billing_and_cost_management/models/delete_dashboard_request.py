from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDashboardRequest(SdkBaseModel):
    arn: str
    """The ARN of the dashboard to be deleted."""


class DeleteDashboardRequestDict(TypedDict):
    arn: str
