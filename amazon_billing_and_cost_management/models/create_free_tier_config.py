from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateFreeTierConfig(SdkBaseModel):
    activated: bool = Field(alias="Activated")
    """Activate or deactivate Amazon Web Services Free Tier."""


class CreateFreeTierConfigDict(TypedDict):
    activated: bool
