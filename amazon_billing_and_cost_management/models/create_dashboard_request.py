from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bcm_dashboards_resource_tag import BcmDashboardsResourceTag, BcmDashboardsResourceTagDict
from .widget import Widget, WidgetDict


class CreateDashboardRequest(SdkBaseModel):
    name: str
    """The name of the dashboard. The name must be unique within your account."""

    description: Optional[str] = UNSET
    """A description of the dashboard's purpose or contents."""

    widgets: list[Widget]
    """An array of widget configurations that define the visualizations to be displayed in the dashboard. Each dashboard
    can contain up to 20 widgets."""

    resource_tags: Optional[list[BcmDashboardsResourceTag]] = Field(default=UNSET, alias="resourceTags")
    """The tags to apply to the dashboard resource for organization and management."""


class CreateDashboardRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    widgets: list[WidgetDict]
    resource_tags: NotRequired[list[BcmDashboardsResourceTagDict]]
