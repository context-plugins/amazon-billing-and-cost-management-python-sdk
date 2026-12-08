from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FreeTierConfig(SdkBaseModel):
    activated: bool = Field(alias="Activated")
    """Activate or deactivate Amazon Web Services Free Tier application."""


class FreeTierConfigDict(TypedDict):
    activated: bool
