from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDashboardRequest(SdkBaseModel):
    arn: str
    """The ARN of the dashboard to retrieve. This is required to uniquely identify the dashboard."""


class GetDashboardRequestDict(TypedDict):
    arn: str
