from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.visual_type import VisualTypeOrStr


class GraphDisplayConfig(SdkBaseModel):
    visual_type: VisualTypeOrStr = Field(alias="visualType")
    """The type of visualization to use for the data."""


class GraphDisplayConfigDict(TypedDict):
    visual_type: VisualTypeOrStr
