from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .widget import Widget, WidgetDict


class UpdateDashboardRequest(SdkBaseModel):
    arn: str
    """The ARN of the dashboard to update."""

    name: str
    """The new name for the dashboard."""

    description: Optional[str] = UNSET
    """The new description for the dashboard."""

    widgets: Optional[list[Widget]] = UNSET
    """The updated array of widget configurations for the dashboard. Replaces all existing widgets."""


class UpdateDashboardRequestDict(TypedDict):
    arn: str
    name: str
    description: NotRequired[str]
    widgets: NotRequired[list[WidgetDict]]
