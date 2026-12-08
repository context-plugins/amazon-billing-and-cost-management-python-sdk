from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .widget_config import WidgetConfig, WidgetConfigDict


class Widget(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier for the widget."""

    title: str
    """The title of the widget."""

    description: Optional[str] = UNSET
    """A description of the widget's purpose or the data it displays."""

    width: Optional[int] = UNSET
    """The width of the widget in column spans. The dashboard layout consists of a grid system."""

    height: Optional[int] = UNSET
    """The height of the widget in row spans. The dashboard layout consists of a grid system."""

    horizontal_offset: Optional[int] = Field(default=UNSET, alias="horizontalOffset")
    """Specifies the starting column position of the widget in the dashboard's grid layout. Used to control widget
    placement."""

    configs: list[WidgetConfig]
    """An array of configurations that define the data queries and display settings for the widget."""


class WidgetDict(TypedDict):
    id: NotRequired[str]
    title: str
    description: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    horizontal_offset: NotRequired[int]
    configs: list[WidgetConfigDict]
