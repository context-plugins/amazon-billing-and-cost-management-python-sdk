from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_tier import CustomTier, CustomTierDict
from .update_free_tier_config import UpdateFreeTierConfig, UpdateFreeTierConfigDict


class UpdateTieringInput(SdkBaseModel):
    free_tier: Optional[UpdateFreeTierConfig] = Field(default=UNSET, alias="FreeTier")
    custom_tiers: Optional[list[CustomTier]] = Field(default=UNSET, alias="CustomTiers")
    """The set of custom tiers for the pricing rule."""


class UpdateTieringInputDict(TypedDict):
    free_tier: NotRequired[UpdateFreeTierConfigDict]
    custom_tiers: NotRequired[list[CustomTierDict]]
