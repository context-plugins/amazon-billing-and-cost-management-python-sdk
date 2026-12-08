from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .widget import Widget, WidgetDict


class GetDashboardResponse(SdkBaseModel):
    arn: str
    """The ARN of the retrieved dashboard."""

    name: str
    """The name of the retrieved dashboard."""

    description: Optional[str] = UNSET
    """The description of the retrieved dashboard."""

    type_: Literal["CUSTOM"] = Field(default="CUSTOM", alias="type")
    """Indicates the dashboard type."""

    widgets: list[Widget]
    """An array of widget configurations that make up the dashboard."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the dashboard was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the dashboard was last modified."""


class GetDashboardResponseDict(TypedDict):
    arn: str
    name: str
    description: NotRequired[str]
    type_: Literal["CUSTOM"]
    widgets: list[WidgetDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
