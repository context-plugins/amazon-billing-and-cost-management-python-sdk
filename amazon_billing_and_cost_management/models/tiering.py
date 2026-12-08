from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_tier import CustomTier, CustomTierDict
from .free_tier_config import FreeTierConfig, FreeTierConfigDict


class Tiering(SdkBaseModel):
    free_tier: Optional[FreeTierConfig] = Field(default=UNSET, alias="FreeTier")
    custom_tiers: Optional[list[CustomTier]] = Field(default=UNSET, alias="CustomTiers")
    """The set of custom tiers for the pricing rule."""


class TieringDict(TypedDict):
    free_tier: NotRequired[FreeTierConfigDict]
    custom_tiers: NotRequired[list[CustomTierDict]]
