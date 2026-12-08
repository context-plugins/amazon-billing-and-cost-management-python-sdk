from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateFreeTierConfig(SdkBaseModel):
    activated: bool = Field(alias="Activated")
    """Activate or deactivate application of Amazon Web Services Free Tier."""


class UpdateFreeTierConfigDict(TypedDict):
    activated: bool
