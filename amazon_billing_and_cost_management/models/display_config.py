from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .graph_display_config import GraphDisplayConfig, GraphDisplayConfigDict


class DisplayConfig(SdkBaseModel):
    """Exactly one member is set."""

    graph: Optional[dict[str, GraphDisplayConfig]] = UNSET
    """The configuration for graphical display of the widget data, including chart type and visual options."""

    table: Optional[dict[str, Any]] = UNSET


class DisplayConfigDict(TypedDict):
    graph: NotRequired[dict[str, GraphDisplayConfigDict]]
    table: NotRequired[dict[str, Any]]
